import requests
from config import url


def search_user():
    while True:
        try:
            user_id = int(input("Enter user ID: "))
        except ValueError:
            print("Enter integer only")
            continue

        endpoint = f"{url}/{user_id}"

        try:
            response = requests.get(endpoint, timeout=10)

            if response.status_code == 200:
                data = response.json()

                print("User found!")
                print("--------------------------------")
                print(f"ID: {data['id']}")
                print(f"Name: {data['name']}")
                print(f"Username: {data['username']}")
                print(f"Email: {data['email']}")
                print(f"Phone Number: {data['phone']}")
                print("--------------------------------")

            elif response.status_code == 404:
                print("User not found")

            else:
                print("Something went wrong")

        except requests.exceptions.RequestException:
            print("Connection error")

        break


if __name__ == "__main__":
    search_user()