import requests
from config import url

def create_user():
    while True:
        name=input("Enter your Full name:").strip()
        username=input("Enter your Username:").strip()
        email=input("Enter your Email Address:").strip().lower()
        phone=input("Enter your Phone number:")
        if name =="":
            print("Enter your name")
            continue
        elif username == " " or len(username) <= 5:
            print("Invalid username")
            continue
        elif email == "" or len(email)<6 or email.count("@")!=1:
            print("Enter a Valid email")
            continue
        elif len(phone) != 10 or not phone.isdigit():
            print("Enter a valid phone number ")
            continue

        user={
            "name":name,
            "username":username,
            "email":email,
            "phone":phone
        }
       
        try:
            response= requests.post(url, json=user,timeout=10)
            if response.status_code==201:
                data = response.json()
                print("Account created successfully")
                print(data["id"])
                return response,data
            else:
                print("Something Went Wrong")
                return response,None
        except requests.exceptions.RequestException:
            print("Connection error")
            return None , None
    