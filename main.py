from fastapi import FastAPI, Request, HTTPException, status
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import csv
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.responses import JSONResponse

templates = Jinja2Templates(directory="templates")

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

accounts=[]

@app.get("/", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html")

@app.get("/account")
def account(request : Request):
    if not accounts:
         load_accounts()
    return templates.TemplateResponse(request, "accounts.html", {"accounts": accounts})

def load_accounts():
    with open("Accounts.csv") as account_file:
        reader = csv.DictReader(account_file)
        
        for row in reader:
            accounts.append(row)


@app.get("/accounts/{account_id}")
def account_detail(request: Request, account_id: str):
    if not accounts:
        load_accounts()

    account = next((acc for acc in accounts if acc['Id'] == account_id), None)
    if account:
        return templates.TemplateResponse(request, "account_detail.html", {"request": request,
                    "account": account,
                    "title": account["Name"]})
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
    

@app.get("/api/accounts/{account_id}")
def get_account(account_id: str):
    if not accounts:
        load_accounts()

    account = next((acc for acc in accounts if acc['Id'] == account_id), None)
    if account:
        return account
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")


@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please check your request and try again."
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "title": exception.status_code,
            "message": message,
        },
        status_code=exception.status_code,
    )