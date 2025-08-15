class libro:
    def __init__(self, titulo, autor, anio_publicacion, codigo):
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
        self.codigo = codigo
        self.disponible = True

    def mostrar_info(self):
        return f"Título: {self.titulo} - Autor: {self.autor} - Año de publicación: {self.anio_publicacion} - Codigo: {self.codigo} - Código: {self.codigo}"

class usuario:
    def __init__(self, nombre, carnet, carrera):
        self.nombre = nombre
        self.carnet = carnet
        self.carrera = carrera
        self.libros_prestados = []

    def mostrar_info(self):
        return f"Nombre: {self.nombre} - Carnet: {self.carnet}"

class RegistroBiblioteca:
    def __init__(self):
        self.libros = []
        self.usuario = []

    def registrar_libro(self, libro):
        if libro.codigo in self.libros:
            print(f"Ya existe un libro con el cógido {libro.codigo}")
        self.libros[libro.codigo] = libro
        print(f"Libro '{libro.titulo}' se ha registrado al sistema con exito. ")

    def registrar_usuario(self, usuario):
        if usuario.carnet in self.usuarios:
            print(f"Ya existe un usuario con el carnet {usuario.carnet}. ")
        self.usuario[usuario.carnet] = usuario
        print(f"Usuario '{usuario.nombre}' se ha registrado al sistema con exito. ")

    def prestar_libro(self, carnet_usuario, codigo_libro):
        if carnet_usuario.carnet not in self.usuario:
            print("El carnet del usuario no existe. ")
            return
        if codigo_libro.codigo not in self.libros:
            print("El libro del usuario no existe. ")
            return
        usuario = self.usuario[carnet_usuario.carnet]
        libro = self.libros[codigo_libro]
        if not libro.disponible:
            print("El libro ya fue prestado. ")
            return
        libro.disponible = False
        usuario.libro_prestados.append(libro)
        print(f"Libro '{libro.titulo}' prestado a {usuario.nombre}. ")

    def mostrar_libros(self):
        if not self.libros:
            print("No hay libros registrados. ")
        else:
            for libro in self.libros.values():
                print(libro.mostrar_info())
    def mostrar_usuarios(self):
        if not self.usuario:
            print("No hay usuarios registrados. ")
        else:
            for usuario in self.usuario.values():
                print(usuario.mostrar_info())

biblioteca = RegistroBiblioteca()
libro1 = libro("El principito", "Antonie de Saint", 1945, "L001")
usuario1 = usuario("Juan", "U001","Ingenieria")
biblioteca.registrar_libro(libro1)
biblioteca.registrar_usuario(usuario1)

biblioteca.prestar_libro("U001", "L001")
biblioteca.mostrar_libros()

