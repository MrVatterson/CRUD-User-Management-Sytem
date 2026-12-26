import requests
from config import url

def view_users():
    
    print("===================================")
    print("REGISTERED USERS")
    print("===================================")
    total=0
    try:
        response=requests.get(url,timeout=10)
        if response.status_code == 200:

            data=response.json()
            for users in data:
                print(f"ID:{users["id"]}")
                print(F"Name:{users["name"]}")
                print(f"Username:{users["username"]}")
                print(f"Email:{users["email"]}")
                print(f"Phone:{users["phone"]}")
                print("----------------------------")
                total= total + 1
            print(f"Total number of users:{total}")
        else:
            print("Something went wrong")
    except requests.exceptions.RequestException:
        print("Connection error")        
    
if __name__ == "__main__":
    view_users()
