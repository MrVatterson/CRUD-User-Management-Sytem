from create_user import create_user
from view_users import view_users
from search_user import search_user
from replace_user import replace_user
from update_user import update_email
from delete_user import delete_user


def main():
    while True:
        print("========================================")
        print("       CRUD USER MANAGEMENT SYSTEM")
        print("========================================")
        print("1. Create User")
        print("2. View All Users")
        print("3. Search User")
        print("4. Replace User Information")
        print("5. Update User Email")
        print("6. Delete User")
        print("7. Exit")
        print("========================================")

        try:
            choice = int(input("Enter your choice (1-7): "))
        except ValueError:
            print("Invalid input. Enter an integer.")
            continue

        if choice == 1:
            create_user()

        elif choice == 2:
            view_users()

        elif choice == 3:
            search_user()

        elif choice == 4:
            replace_user()

        elif choice == 5:
            update_email()

        elif choice == 6:
            delete_user()

        elif choice == 7:
            print("Thank you for using the system. Goodbye!")
            break

        else:
            print("Invalid choice. Enter a number from 1 to 7.")

        print()


if __name__ == "__main__":
    main()