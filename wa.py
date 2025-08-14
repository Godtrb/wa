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

class PrestamosLibros:
    def __init__(self):
        self.LibrosPrestados = {}

    def Prestar(self,libros):
        codigo_buscado = input("Ingresar el codigo del libro a prestar: ")
        if codigo_buscado in self.libros:
            libroprestado = self.libros[codigo_buscado]

            del self.libros[codigo_buscado]
            print("Libro dado en prestamo.\n")
        else:
            print("Libro no encontrado.\n")

