import requests
from config import url

def replace_user():
    while True:
        try:
            user_id=int(input("Enter User ID:"))
        except ValueError:
            print("Enter an integer")
            continue

        new_name=input("Enter a new name:").strip()
        new_username=input("Enter a new username:").strip()
        new_email=input("Enter new email:").strip().lower()
        new_phone_number=input("Enter new number:").strip()

        if new_name =="":
                    print("Enter your name")
                    continue
        elif new_username == " " or len(new_username) <= 5:
                    print("Invalid username")
                    continue
        elif new_email == "" or len(new_email)<6 or new_email.count("@")!=1:
                    print("Enter a Valid email")
                    continue
        elif len(new_phone_number) != 10 or not new_phone_number.isdigit():
                    print("Enter a valid phone number ")
                    continue

        new_user={  
            "name":new_name,
            "username":new_username,
            "email":new_email,
            "phone":new_phone_number             
        }
        endpoint=f"{url}/{user_id}"
        try:
            response=requests.put(endpoint,json=new_user,timeout=10)
            if response.status_code == 200:
                data=response.json()
                print("User information successfully replaced!")
                print("----------------------------------")
                print(f"ID: {data['id']}")
                print(f"Name: {data['name']}")
                print(f"Username:{data["username"]}")
                print(f"Email:{data["email"]}")
                print(f"Phone:{data["phone"]}")
                print("----------------------------------")
            elif response.status_code == 404:
                print("User Not Found")
            else:
                  print("Something went wrong")
        except requests.exceptions.RequestException:
            print("Connection error")

        break

if __name__ == "__main__":
    replace_user()

 
