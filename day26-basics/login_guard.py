logged_in=True
def login_required(func):
    def wrapper(*args,**kwargs):
        if logged_in:
            return func(*args,**kwargs)
        else:
            print("Please login First:")
    return wrapper
@login_required
def show_marks(name,marks):
    print(name,"marks:",marks)
show_marks("Aman",90)
logged_in=False
show_marks("Aman",90)