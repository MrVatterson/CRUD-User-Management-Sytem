import requests
from config import url

def update_email():
    while True:
            try:
                user_id=int(input("Enter User ID:"))
            except ValueError:
                print("Enter an integer")
                continue
    
            new_email=input("Enter new email:").strip().lower()
        
            if new_email == "" or len(new_email)<6 or new_email.count("@")!=1:
                        print("Enter a Valid email")
                        continue
    
            new_user_email={  
                "email":new_email,              
            }
            endpoint=f"{url}/{user_id}"
            try:
                response=requests.patch(endpoint,json=new_user_email,timeout=10)
                if response.status_code == 200:
                    data=response.json()
                    print("Email successfully updated")
                    print("----------------------------------")
                    print(f"ID: {data['id']}")
                    print(f"Name: {data['name']}")
                    print(f"New Email: {data['email']}")
                    print("----------------------------------")
                elif response.status_code == 404:
                    print("User Not Found")
                else:
                      print("Something went wrong")
            except requests.exceptions.RequestException:
                print("Connection error")
    
            break

if __name__=="__main__":
    update_email()
    