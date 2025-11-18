class Hospital:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__doctores = []

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def doctores(self):
        return self.__doctores

    @doctores.setter
    def doctores(self, lista_doctores):
        self.__doctores = lista_doctores

    def agregar_doctor(self, doctor):
        """Agregar un doctor al hospital"""
        self.__doctores.append(doctor)

    def eliminar_doctor(self, dni):
        """Eliminar doctor por DNI"""
        self.__doctores = [doc for doc in self.__doctores if doc.dni != dni]

    def buscar_doctor(self, dni):
        """Buscar doctor por DNI"""
        for doctor in self.__doctores:
            if doctor.dni == dni:
                return doctor
        return None

    def __str__(self):
        return f"{self.nombre} - {len(self.doctores)} doctores"