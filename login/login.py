user_data={}

def register():
    user_name=input("enter your user_name :")
    user_data[user_name] = {
        "name": user_name,
        "password": int(input("Enter your password: ")),
        "age": int(input("Enter your age: ")),
        "city": input("Enter your city: "),
        "email": input("Enter your email: ")
    }
    print("please login here")
    login()


def user_info(log_name):
    return f"WELCOME TO DASHBOARD \n USERNAME : {user_data[log_name]['name']} \n AGE:{user_data[log_name]['age']},\n CITY:{user_data[log_name]['city']} \n EMAIL:{user_data[log_name]['email']}"



def login():
    log_name=input("enter your user_name :")
    password=int(input("enter your password :"))
    if log_name in user_data:
        if password==user_data[log_name]['password']:
            print(user_info(log_name))
        else:
            reset_pass(log_name)
    else:
        print("user_name and password are not registered")
        print("please Register here")
        register()




def reset_pass(log_name):
    if log_name in user_data:
        print("Your password is wrong please reset your password")
        data=input(" enter your email")
        if data==user_data[log_name]['email']:
            new_pass=int(input("enter your new password"))
            user_data["password"]=new_pass
            login()
        else:
            print("please enter your registered email")



def main():
    while(True):
        print("\n 1.Register \n 2.login \n 3.exit")
        choice1=int(input("enter your choice :"))
        if choice1==1:
            register()
        elif choice1==2:
            login()
        else:
            exit()
        
if __name__=="__main__":
    main()