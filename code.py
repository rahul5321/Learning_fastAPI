#height =[5.5,6.1,4.10,6.0]
# colour = ['red','blue','green','yellow']
# height.append(5.4)
# heights_and_colours = [height, colour]
# print(heights_and_colours)
# print(heights_and_colours[1][2])

# a=10
# b=5
# add, sub = a+b, a-b
# print(add, sub)

# Fibonacci series:
# the sum of two elements defines the next
# a, b = 0, 1
# while a < 10:
#     print(a)
#     a, b = b, a+b


# a, b = 0, 1
# while a < 1000:
#     print(a, end=',')
#     a, b = b, a+b

# for i in range(5):
#     print(str(i) + ' -> ' + str(i**2))

# lst = list(range(10,100,10))
# for i in lst:
#     print(i)


def ask_ok(prompt, retries=3, reminder='Please try again!'):
    while True:
        reply = input(prompt)
        if reply in {'y', 'ye', 'yes'}:
            return True
        if reply in {'n', 'no', 'nop', 'nope'}:
            return False
        retries = retries - 1
        if retries < 0:
            raise ValueError('invalid user response')
        print(reminder)

print(ask_ok('Do you really want to quit?\n'))