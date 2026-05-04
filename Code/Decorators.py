def my_decorator(func):
    def wrapper():
        print("Something before the function runs")
        func()
        print("Something after the function runs")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()


#logical programming example
def login_required(func):
    def wrapper(user):
        if user == "admin":
            return func(user)
        else:
            print("Access Denied!")
    return wrapper

@login_required
def dashboard(user):
    print(f"Welcome to dashboard, {user}")

dashboard("admin")
dashboard("guest")