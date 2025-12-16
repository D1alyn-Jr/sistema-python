import  json
from user import Usuario


class UserRegistry:
    def __init__(self):
        self.usuarios = []
        self.cargar()

    def cargar(self):
        try:
            archivo = open("users.json", "r")
            self.usuarios = json.load(archivo)
            archivo.close()
        except:
            self.usuarios = []

    def guardar(self):
        archivo = open("users.json", "w")
        json.dump(self.usuarios, archivo)
        archivo.close()

    def registrar(self, usuario):
        for u in self.usuarios:
            if u["email"] == usuario.email:
                print("Email saved.")
                return

        self.usuarios.append(usuario.to_dict())
        self.guardar()
        print("User saved.")

    def login(self, email, password):
        for u in self.usuarios:
            if u["email"] == email and u["password"] == password:
                print("Log in succesfully.")
                return True

        print("The user or password is incorrect.")
        return False