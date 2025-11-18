import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from model.doctor import Doctor
from model.hospital import Hospital


class Controller:
    def __init__(self):
        self.__hospitales = []
        self.__cargar_datos_iniciales()

    @property
    def hospitales(self):
        return self.__hospitales

    def __cargar_datos_iniciales(self):
        """Cargar datos de ejemplo con múltiples hospitales y doctores"""

        # Hospital Central
        hospital_central = Hospital("Hospital Central")
        doctores_central = [
            Doctor("Juan", "Pérez", "1001", "Cardiólogo"),
            Doctor("María", "Gómez", "1002", "Pediatra"),
            Doctor("Luis", "Rojas", "1003", "Cirujano")
        ]
        for doctor in doctores_central:
            hospital_central.agregar_doctor(doctor)
        self.__hospitales.append(hospital_central)

        # Hospital del Norte
        hospital_norte = Hospital("Hospital del Norte")
        doctores_norte = [
            Doctor("Roberto", "Silva", "2001", "Traumatólogo"),
            Doctor("Carmen", "Vargas", "2002", "Pediatra")
        ]
        for doctor in doctores_norte:
            hospital_norte.agregar_doctor(doctor)
        self.__hospitales.append(hospital_norte)

    def agregar_hospital(self, nombre_hospital):
        """Agregar un nuevo hospital al sistema"""
        # Verificar si ya existe un hospital con ese nombre
        for hospital in self.__hospitales:
            if hospital.nombre.lower() == nombre_hospital.lower():
                return False, "Ya existe un hospital con ese nombre"

        nuevo_hospital = Hospital(nombre_hospital)
        self.__hospitales.append(nuevo_hospital)
        return True, f"Hospital '{nombre_hospital}' agregado exitosamente"

    def agregar_doctor(self, nombre, apellido, dni, especialidad, nombre_hospital):
        """Agregar un nuevo doctor a un hospital específico"""
        # Verificar si el DNI ya existe en cualquier hospital
        if self.search_by_dni(dni) is not None:
            return False, "Ya existe un doctor con ese DNI"

        # Buscar el hospital
        hospital_destino = None
        for hospital in self.__hospitales:
            if hospital.nombre == nombre_hospital:
                hospital_destino = hospital
                break

        if hospital_destino is None:
            return False, "Hospital no encontrado"

        # Crear y agregar el doctor
        nuevo_doctor = Doctor(nombre, apellido, dni, especialidad)
        hospital_destino.agregar_doctor(nuevo_doctor)
        return True, f"Dr. {nombre} {apellido} agregado exitosamente a {nombre_hospital}"

    def get_nombres_hospitales(self):
        """Obtener lista de nombres de hospitales para el ComboBox"""
        return [hospital.nombre for hospital in self.__hospitales]

    def get_info_hospitales(self):
        """Obtener información completa de todos los hospitales"""
        info = []
        for hospital in self.__hospitales:
            info.append({
                "nombre": hospital.nombre,
                "cantidad_doctores": len(hospital.doctores),
                "doctores": [f"Dr. {doc.nombre} {doc.apellido} - {doc.especialidad}" for doc in hospital.doctores]
            })
        return info

    def search_by_dni(self, dni):
        """
        Buscar doctor por DNI en todos los hospitales
        """
        for hospital in self.__hospitales:
            for doctor in hospital.doctores:
                if doctor.dni == dni:
                    return {
                        "hospital": hospital.nombre,
                        "doctor": {
                            "nombre": doctor.nombre,
                            "apellido": doctor.apellido,
                            "dni": doctor.dni,
                            "especialidad": doctor.especialidad
                        }
                    }
        return None