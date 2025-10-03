import os
import time
import webbrowser

os.system("title detrax login + link if required.")

print("""This is a security program made by detrax to secure a link for personnal use.
      This file will change each 1 - 3 months, be aware of password or username changes.""")

time.sleep(3)

username = "defaultusername" ##change it by your username

loginuser = input("Put your username please: ")
if loginuser == username:
    print("username is correct !")
    time.sleep(1)

    password = "defaultpassword" ##change it byr your default password
    userpassword = input("Put your password: ")

    if userpassword == password:
        print("Login Success !")

        time.sleep(3)

        downloadlinkpos = "y"
        downloadlinkneg = "n"
        user = input("""
                             If you want to access the link, please enter 'y'.
                             Eather, please type 'n', and the program will close by itself.
                             If you enter another character, the program will close.
                             ENTER YOUR ANSWER:  """)
        
        if user == downloadlinkpos:
            print("opening browser...")
            
            url = "https://github.com/detrax07" ##should be replaced by your link
            webbrowser.open(url)

            print("enjoy ! program is closing in 10sec.")
            time.sleep(10)
        elif user == downloadlinkneg:
            print("Thats your choice, program will close in 3 sec.")
            time.sleep(3)
        else:
            print("Unknow character, program will close in 3sec, try again later.")
            time.sleep(3)
         
    else:
        print("Error ! password is incorrect, please try again.")
        time.sleep(3)

else:
    print("your username is incorrect, prgramm is closing, ETA: 3 SECONDS.")

    time.sleep(3)
