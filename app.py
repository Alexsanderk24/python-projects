user_data={'user1':{'name':'alex','password':3344,'city':'chennai','age':22}}

def user_info(log_name,log_pass):
    if user_data['user1']['name']==log_name:
        print("NAME:",user_data['user1']['name'],"CITY :", user_data['user1']['city'],"AGE:",user_data['user1']['age'])
    elif 'user2' in user_data:
        print("NAME:",user_data['user2']['name'],"CITY :",user_data['user2']['city'],"AGE:",user_data['user2']['age'])



def login(log_name,log_pass):
    if log_name==user_data['user1']['name'] and log_pass==user_data['user1']['password']:
        user_info(log_name,log_pass)
    elif log_name==user_data['user1']['name'] and log_pass!=user_data['user1']['password']:
        forgot_pass(log_name,log_pass)
    elif log_name==user_data['user2']['name'] and log_pass==user_data['user2']['password']:
        user_info(log_name,log_pass)
    else:
        register(log_name,log_pass)
        




def register():
    print("regsitered successfully")
    print("NAME:",user_data['user2']['name'],"CITY :",user_data['user2']['city'],"AGE:",user_data['user2']['age'])


def forgot_pass(log_name,new_pass):
    name=input("re enter your name to reset password")
    if name ==user_data['user1']['name']:
        new_password=int(input("enter your new password"))
        user_data['user1']['password']=new_password
        login(log_name,new_password)

        
        


def main():
    print("Try to login or register")
    choice_1=input("do yo want register yes or no").lower()
    if choice_1=='yes' or choice_1=='y':
        user_data['user2'] = {
        'name': input("Enter your name: "),
        'password': int(input("Enter your password: ")),
        'city': input("Enter your city: "),
        'age': int(input("Enter your age: ")) }
        register()
        log_name=input("enter login_name")
        log_pass=int(input("enter your password"))
        login(log_name,log_pass)
        
            
    else:
        log_name=input("enter login_name")
        log_pass=int(input("enter your password"))
        login(log_name,log_pass)
    

if __name__=="__main__":
    main()
        

