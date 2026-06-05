from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import csv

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
        raise HTTPException(status_code=404, detail="Account not found")