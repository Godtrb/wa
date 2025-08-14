class Libros:
    def __init__(self, titulo, autor, año_de_publicacion,codigo):
        self.codigo = codigo
        self.titulo = titulo
        self.autor= autor
        self.año_de_publicacion= año_de_publicacion

    def mostrar_info(self):
        return f"Codigo: {self.codigo} - Titulo: {self.titulo} - Año de publicacion: {self.año_de_publicacion} - Autor : {self.autor} - Publicacion : {self.autor}"

class RegistroLibros:
    def __init__(self):
        self.libros = {}

    def agregar(self):
        try:
            codigo = input("Ingresar codigo del libro: ")
            if codigo in self.libros:
                print("Ya existe un libro bajo este codigo.\n")
                return

            titulo = input("Ingresar titulo del libro: ")
            año_de_publicacion = int(input("Ingresar año de publicacion del libro: "))
            autor = input("Ingresar autor del libro: ")
            self.libros[codigo] = Libros(titulo,autor,año_de_publicacion,codigo)
            print("Libro agregado.\n")
        except ValueError:
            print("Error: El año de publicacion debe ser un numero entero.\n")

    def mostrar(self):
        if not self.libros:
            print("No hay libros registrados.\n")
            return

        print("\nLista de libros registrados.\n:")
        for i, libros in enumerate(self.libros.values(), start=1):
            print(f"{i}. {libros.mostrar_info()}")
        print()
class Usuario:
    def __init__(self, nombre, carnet, carrera):
        self.nombre = nombre
        self.carnet = carnet
        self.carrera = carrera
        self.LibrosPrestados={}
    def mostrar_info_user(self):
        return f"Carnet: {self.carnet} - Nombre: {self.nombre} - Carrera: {self.carrera}"

class RegistroUsuario:
    def __init__(self):
        self.usuarios = {}

    def agregar_user(self):

            carne = input("Ingresar carne del usuario: ")
            if carne in self.usuarios:
                print("Ya existe un usuario bajo este codigo.\n")
                return

            name = input("Ingresar nombre del usuario: ")
            carrera = input("Ingresar carreca que cursa el usuario: ")
            self.usuarios[carne] = Usuario(name,carne,carrera)
            print("Usuario agregado.\n")
    def mostrar_user(self):
        if not self.usuarios:
            print("No hay usuarios registrados.\n")
            return

        print("\nLista de usuarios registrados.\n:")
        for i, usuarioss in enumerate(self.usuarios.values(), start=1):
            print(f"{i}. {usuarioss.mostrar_info_user()}")
        print()

class PrestamosLibros:
    def __init__(self):

        def Prestar(libros,usuarios):
            codigo_libro_buscado = input("Ingresar el codigo del libro a prestar: ")
            if codigo_libro_buscado in libros:
                libroprestado = libros[codigo_libro_buscado]
                codigo_buscado_user = input("Ingresar el codigo del libro a prestar: ")
                if codigo_buscado_user in usuarios:
                    libroprestado = usuarios[codigo_buscado_user]
                    usuarios.LibroPrestados[codigo_buscado_user] = libroprestado
                    del libros[codigo_buscado_user]
                    print("Libro dado en prestamo.\n")
                else:
                    print("Usuario no encontrado.\n")
            else:
                print("Libro no encontrado.\n")
