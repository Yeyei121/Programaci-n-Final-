class Doctor:
    def __init__(self, nombre, apellido, dni, especialidad):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__dni = dni
        self.__especialidad = especialidad

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def apellido(self):
        return self.__apellido

    @apellido.setter
    def apellido(self, valor):
        self.__apellido = valor

    @property
    def dni(self):
        return self.__dni

    @dni.setter
    def dni(self, valor):
        self.__dni = valor

    @property
    def especialidad(self):
        return self.__especialidad

    @especialidad.setter
    def especialidad(self, valor):
        self.__especialidad = valor

    def __str__(self):
        return f"Dr. {self.nombre} {self.apellido} - {self.especialidad} ({self.dni})"