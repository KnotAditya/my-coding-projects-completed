password = input("enter your password:")
password_1 = input("confirm your password:")
# use two variables so the user can enter 2 passwords, the secound variable is to confirm the password

if password == password_1 :
    print("continue")
    #if the password is equal to password_1 then it will say continue
elif password != password_1:
    print("incorrect try again")
    #if the password is not equal to password_1 then it will say incorrect try again
