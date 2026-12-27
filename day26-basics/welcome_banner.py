def add_star(func):
   
    def wrapper():
        print("*****************")
        func()
        print("*****************")
    return wrapper
        
@add_star
def welcome():
    print("welcome to my shop")
welcome()