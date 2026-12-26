import requests
from config import url


def delete_user():
    while True:
        try:
            user_id = int(input("Enter User ID: "))
        except ValueError:
            print("Enter an integer")
            continue

        endpoint = f"{url}/{user_id}"

        while True:
            confirm = input("Are you sure you want to delete this user? (yes/no): ").strip().lower()

            if confirm == "yes":
                try:
                    response = requests.delete(endpoint, timeout=10)

                    if response.status_code in (200, 204):
                        print("User successfully deleted!")

                    elif response.status_code == 404:
                        print("User not found")

                    else:
                        print("Something went wrong")

                except requests.exceptions.RequestException:
                    print("Connection error")

                break

            elif confirm == "no":
                print("Operation cancelled.")
                break

            else:
                print("Enter (yes/no)")

        break


if __name__ == "__main__":
    delete_user()