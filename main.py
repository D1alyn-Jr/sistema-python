from user_registry import UserRegistry
from user import Usuario
from menu_cart import menu_tienda

registry = UserRegistry()

while True:
    print("1. Register user")
    print("2. Login")
    print("3. Exit")

    option = input("Choose an option: ")

    if option == "1":
        name = input("Enter name: ")
        surname = input("Enter last name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        usuario = Usuario(name, surname, email, password)
        registry.registrar(usuario)

    elif option == "2":
        email = input("Enter email: ")
        password = input("Enter password: ")

        if registry.login(email, password):
            menu_tienda()
        else:
            print("The user or password is incorrect.")

    elif option == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid option, try again.")