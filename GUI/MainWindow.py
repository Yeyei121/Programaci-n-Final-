# -*- coding: utf-8 -*-

################################################################################
## Form implementation generated from reading UI file 'MainWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from controller.controller import Controller

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
                           QCursor, QFont, QFontDatabase, QGradient,
                           QIcon, QImage, QKeySequence, QLinearGradient,
                           QPainter, QPalette, QPixmap, QRadialGradient,
                           QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMessageBox, QGroupBox,
                               QHBoxLayout, QHeaderView, QLabel, QLineEdit, QMenu,
                               QMenuBar, QPushButton, QSizePolicy, QStatusBar,
                               QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget,
                               QTabWidget, QGridLayout, QComboBox)


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1000, 700)
        self.action_buscar_doctor = QAction(MainWindow)
        self.action_buscar_doctor.setObjectName(u"action_buscar_doctor")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")

        # Tab Widget
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")

        # Pestaña 1: Búsqueda
        self.tab_busqueda = QWidget()
        self.tab_busqueda.setObjectName(u"tab_busqueda")
        self.verticalLayout_2 = QVBoxLayout(self.tab_busqueda)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")

        self.label_titulo = QLabel(self.tab_busqueda)
        self.label_titulo.setObjectName(u"label_titulo")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.label_titulo.setFont(font)
        self.label_titulo.setAlignment(Qt.AlignCenter)
        self.verticalLayout_2.addWidget(self.label_titulo)

        self.groupBox_busqueda = QGroupBox(self.tab_busqueda)
        self.groupBox_busqueda.setObjectName(u"groupBox_busqueda")
        self.horizontalLayout = QHBoxLayout(self.groupBox_busqueda)
        self.horizontalLayout.setObjectName(u"horizontalLayout")

        self.label_dni = QLabel(self.groupBox_busqueda)
        self.label_dni.setObjectName(u"label_dni")
        self.horizontalLayout.addWidget(self.label_dni)

        self.txt_dni = QLineEdit(self.groupBox_busqueda)
        self.txt_dni.setObjectName(u"txt_dni")
        self.horizontalLayout.addWidget(self.txt_dni)

        self.btn_buscar = QPushButton(self.groupBox_busqueda)
        self.btn_buscar.setObjectName(u"btn_buscar")
        self.horizontalLayout.addWidget(self.btn_buscar)

        self.btn_limpiar = QPushButton(self.groupBox_busqueda)
        self.btn_limpiar.setObjectName(u"btn_limpiar")
        self.horizontalLayout.addWidget(self.btn_limpiar)

        self.btn_listar_todos = QPushButton(self.groupBox_busqueda)
        self.btn_listar_todos.setObjectName(u"btn_listar_todos")
        self.horizontalLayout.addWidget(self.btn_listar_todos)

        self.verticalLayout_2.addWidget(self.groupBox_busqueda)

        self.label_resultados = QLabel(self.tab_busqueda)
        self.label_resultados.setObjectName(u"label_resultados")
        self.verticalLayout_2.addWidget(self.label_resultados)

        self.tbl_resultados = QTableWidget(self.tab_busqueda)
        self.tbl_resultados.setObjectName(u"tbl_resultados")
        self.verticalLayout_2.addWidget(self.tbl_resultados)

        self.lbl_estado = QLabel(self.tab_busqueda)
        self.lbl_estado.setObjectName(u"lbl_estado")
        self.verticalLayout_2.addWidget(self.lbl_estado)

        self.tabWidget.addTab(self.tab_busqueda, "")

        self.tab_gestion = QWidget()
        self.tab_gestion.setObjectName(u"tab_gestion")
        self.verticalLayout_3 = QVBoxLayout(self.tab_gestion)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")

        self.groupBox_hospital = QGroupBox(self.tab_gestion)
        self.groupBox_hospital.setObjectName(u"groupBox_hospital")
        self.horizontalLayout_2 = QHBoxLayout(self.groupBox_hospital)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")

        self.label_nombre_hospital = QLabel(self.groupBox_hospital)
        self.label_nombre_hospital.setObjectName(u"label_nombre_hospital")
        self.horizontalLayout_2.addWidget(self.label_nombre_hospital)

        self.txt_nombre_hospital = QLineEdit(self.groupBox_hospital)
        self.txt_nombre_hospital.setObjectName(u"txt_nombre_hospital")
        self.horizontalLayout_2.addWidget(self.txt_nombre_hospital)

        self.btn_agregar_hospital = QPushButton(self.groupBox_hospital)
        self.btn_agregar_hospital.setObjectName(u"btn_agregar_hospital")
        self.horizontalLayout_2.addWidget(self.btn_agregar_hospital)

        self.verticalLayout_3.addWidget(self.groupBox_hospital)

        self.groupBox_doctor = QGroupBox(self.tab_gestion)
        self.groupBox_doctor.setObjectName(u"groupBox_doctor")
        self.gridLayout = QGridLayout(self.groupBox_doctor)
        self.gridLayout.setObjectName(u"gridLayout")

        self.label_nombre_doctor = QLabel(self.groupBox_doctor)
        self.label_nombre_doctor.setObjectName(u"label_nombre_doctor")
        self.gridLayout.addWidget(self.label_nombre_doctor, 0, 0, 1, 1)

        self.txt_nombre_doctor = QLineEdit(self.groupBox_doctor)
        self.txt_nombre_doctor.setObjectName(u"txt_nombre_doctor")
        self.gridLayout.addWidget(self.txt_nombre_doctor, 0, 1, 1, 1)

        self.label_apellido_doctor = QLabel(self.groupBox_doctor)
        self.label_apellido_doctor.setObjectName(u"label_apellido_doctor")
        self.gridLayout.addWidget(self.label_apellido_doctor, 0, 2, 1, 1)

        self.txt_apellido_doctor = QLineEdit(self.groupBox_doctor)
        self.txt_apellido_doctor.setObjectName(u"txt_apellido_doctor")
        self.gridLayout.addWidget(self.txt_apellido_doctor, 0, 3, 1, 1)

        self.label_dni_doctor = QLabel(self.groupBox_doctor)
        self.label_dni_doctor.setObjectName(u"label_dni_doctor")
        self.gridLayout.addWidget(self.label_dni_doctor, 1, 0, 1, 1)

        self.txt_dni_doctor = QLineEdit(self.groupBox_doctor)
        self.txt_dni_doctor.setObjectName(u"txt_dni_doctor")
        self.gridLayout.addWidget(self.txt_dni_doctor, 1, 1, 1, 1)

        self.label_especialidad_doctor = QLabel(self.groupBox_doctor)
        self.label_especialidad_doctor.setObjectName(u"label_especialidad_doctor")
        self.gridLayout.addWidget(self.label_especialidad_doctor, 1, 2, 1, 1)

        self.txt_especialidad_doctor = QLineEdit(self.groupBox_doctor)
        self.txt_especialidad_doctor.setObjectName(u"txt_especialidad_doctor")
        self.gridLayout.addWidget(self.txt_especialidad_doctor, 1, 3, 1, 1)

        self.label_hospital_doctor = QLabel(self.groupBox_doctor)
        self.label_hospital_doctor.setObjectName(u"label_hospital_doctor")
        self.gridLayout.addWidget(self.label_hospital_doctor, 2, 0, 1, 1)

        self.combo_hospitales = QComboBox(self.groupBox_doctor)
        self.combo_hospitales.setObjectName(u"combo_hospitales")
        self.gridLayout.addWidget(self.combo_hospitales, 2, 1, 1, 1)

        self.btn_agregar_doctor = QPushButton(self.groupBox_doctor)
        self.btn_agregar_doctor.setObjectName(u"btn_agregar_doctor")
        self.gridLayout.addWidget(self.btn_agregar_doctor, 2, 3, 1, 1)

        self.verticalLayout_3.addWidget(self.groupBox_doctor)

        self.groupBox_lista_hospitales = QGroupBox(self.tab_gestion)
        self.groupBox_lista_hospitales.setObjectName(u"groupBox_lista_hospitales")
        self.verticalLayout_4 = QVBoxLayout(self.groupBox_lista_hospitales)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")

        self.tbl_hospitales = QTableWidget(self.groupBox_lista_hospitales)
        self.tbl_hospitales.setObjectName(u"tbl_hospitales")
        self.verticalLayout_4.addWidget(self.tbl_hospitales)

        self.btn_actualizar_lista = QPushButton(self.groupBox_lista_hospitales)
        self.btn_actualizar_lista.setObjectName(u"btn_actualizar_lista")
        self.verticalLayout_4.addWidget(self.btn_actualizar_lista)

        self.verticalLayout_3.addWidget(self.groupBox_lista_hospitales)

        self.tabWidget.addTab(self.tab_gestion, "")

        self.verticalLayout.addWidget(self.tabWidget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1000, 22))
        self.menu_doctores = QMenu(self.menubar)
        self.menu_doctores.setObjectName(u"menu_doctores")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menu_doctores.menuAction())
        self.menu_doctores.addAction(self.action_buscar_doctor)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)

        QMetaObject.connectSlotsByName(MainWindow)

        self.controller = Controller()
        self.configurar_interfaz()

    def configurar_interfaz(self):
        """Configurar todos los elementos de la interfaz"""
        headers_busqueda = ["Hospital", "Nombre", "Apellido", "DNI", "Especialidad"]
        self.tbl_resultados.setColumnCount(len(headers_busqueda))
        self.tbl_resultados.setHorizontalHeaderLabels(headers_busqueda)
        self.tbl_resultados.setSelectionBehavior(QTableWidget.SelectRows)
        self.tbl_resultados.setEditTriggers(QTableWidget.NoEditTriggers)

        headers_hospitales = ["Hospital", "Cantidad de Doctores", "Doctores"]
        self.tbl_hospitales.setColumnCount(len(headers_hospitales))
        self.tbl_hospitales.setHorizontalHeaderLabels(headers_hospitales)
        self.tbl_hospitales.setSelectionBehavior(QTableWidget.SelectRows)
        self.tbl_hospitales.setEditTriggers(QTableWidget.NoEditTriggers)

        self.btn_buscar.clicked.connect(self.buscar_doctor)
        self.btn_limpiar.clicked.connect(self.limpiar_busqueda)
        self.txt_dni.returnPressed.connect(self.buscar_doctor)
        self.action_buscar_doctor.triggered.connect(self.buscar_doctor)
        self.btn_listar_todos.clicked.connect(self.listar_todos_doctores)

        self.btn_agregar_hospital.clicked.connect(self.agregar_hospital)
        self.btn_agregar_doctor.clicked.connect(self.agregar_doctor)
        self.btn_actualizar_lista.clicked.connect(self.actualizar_lista_hospitales)


        self.actualizar_combo_hospitales()
        self.actualizar_lista_hospitales()


    def buscar_doctor(self):
        """Buscar doctor por DNI"""
        dni = self.txt_dni.text().strip()

        if not dni:
            self.mostrar_mensaje("Error", "Por favor ingrese un DNI válido")
            return

        resultado = self.controller.search_by_dni(dni)

        if resultado:
            self.mostrar_resultado_tabla(resultado)
            self.lbl_estado.setText("Doctor encontrado exitosamente")
        else:
            self.mostrar_mensaje("No encontrado", f"No se encontró doctor con DNI: {dni}")
            self.limpiar_tabla_busqueda()
            self.lbl_estado.setText("Doctor no encontrado")

    def listar_todos_doctores(self):
        """Listar todos los doctores de todos los hospitales"""
        todos_doctores = []
        for hospital in self.controller.hospitales:
            for doctor in hospital.doctores:
                todos_doctores.append({
                    "hospital": hospital.nombre,
                    "doctor": doctor
                })

        self.tbl_resultados.setRowCount(len(todos_doctores))

        for i, item in enumerate(todos_doctores):
            doctor = item["doctor"]
            self.tbl_resultados.setItem(i, 0, QTableWidgetItem(item["hospital"]))
            self.tbl_resultados.setItem(i, 1, QTableWidgetItem(doctor.nombre))
            self.tbl_resultados.setItem(i, 2, QTableWidgetItem(doctor.apellido))
            self.tbl_resultados.setItem(i, 3, QTableWidgetItem(doctor.dni))
            self.tbl_resultados.setItem(i, 4, QTableWidgetItem(doctor.especialidad))

        self.tbl_resultados.resizeColumnsToContents()
        self.lbl_estado.setText(f"Mostrando {len(todos_doctores)} doctores")

    def mostrar_resultado_tabla(self, resultado):
        """Mostrar resultado en la tabla"""
        self.tbl_resultados.setRowCount(1)
        doctor = resultado["doctor"]

        self.tbl_resultados.setItem(0, 0, QTableWidgetItem(resultado["hospital"]))
        self.tbl_resultados.setItem(0, 1, QTableWidgetItem(doctor["nombre"]))
        self.tbl_resultados.setItem(0, 2, QTableWidgetItem(doctor["apellido"]))
        self.tbl_resultados.setItem(0, 3, QTableWidgetItem(doctor["dni"]))
        self.tbl_resultados.setItem(0, 4, QTableWidgetItem(doctor["especialidad"]))

        self.tbl_resultados.resizeColumnsToContents()

    def limpiar_busqueda(self):
        """Limpiar campos de búsqueda"""
        self.txt_dni.clear()
        self.limpiar_tabla_busqueda()
        self.lbl_estado.setText("Ingrese un DNI para buscar doctor")

    def limpiar_tabla_busqueda(self):
        """Limpiar la tabla de resultados de búsqueda"""
        self.tbl_resultados.setRowCount(0)

    def actualizar_combo_hospitales(self):
        """Actualizar el ComboBox con la lista de hospitales"""
        self.combo_hospitales.clear()
        hospitales = self.controller.get_nombres_hospitales()
        for hospital in hospitales:
            self.combo_hospitales.addItem(hospital)

    def actualizar_lista_hospitales(self):
        """Actualizar la tabla de hospitales registrados"""
        info_hospitales = self.controller.get_info_hospitales()
        self.tbl_hospitales.setRowCount(len(info_hospitales))

        for i, hospital in enumerate(info_hospitales):
            self.tbl_hospitales.setItem(i, 0, QTableWidgetItem(hospital["nombre"]))
            self.tbl_hospitales.setItem(i, 1, QTableWidgetItem(str(hospital["cantidad_doctores"])))

            doctores_text = ", ".join(hospital["doctores"][:3])
            if len(hospital["doctores"]) > 3:
                doctores_text += f" ... (+{len(hospital['doctores']) - 3} más)"
            self.tbl_hospitales.setItem(i, 2, QTableWidgetItem(doctores_text))

        self.tbl_hospitales.resizeColumnsToContents()

    def agregar_hospital(self):
        """Agregar un nuevo hospital"""
        nombre_hospital = self.txt_nombre_hospital.text().strip()

        if not nombre_hospital:
            self.mostrar_mensaje("Error", "Por favor ingrese un nombre para el hospital")
            return

        exito, mensaje = self.controller.agregar_hospital(nombre_hospital)

        if exito:
            self.mostrar_mensaje("Éxito", mensaje)
            self.txt_nombre_hospital.clear()
            self.actualizar_combo_hospitales()
            self.actualizar_lista_hospitales()
        else:
            self.mostrar_mensaje("Error", mensaje)

    def agregar_doctor(self):
        """Agregar un nuevo doctor"""
        nombre = self.txt_nombre_doctor.text().strip()
        apellido = self.txt_apellido_doctor.text().strip()
        dni = self.txt_dni_doctor.text().strip()
        especialidad = self.txt_especialidad_doctor.text().strip()
        hospital_seleccionado = self.combo_hospitales.currentText()

        if not all([nombre, apellido, dni, especialidad]):
            self.mostrar_mensaje("Error", "Por favor complete todos los campos del doctor")
            return

        if not hospital_seleccionado:
            self.mostrar_mensaje("Error", "Por favor seleccione un hospital")
            return

        exito, mensaje = self.controller.agregar_doctor(nombre, apellido, dni, especialidad, hospital_seleccionado)

        if exito:
            self.mostrar_mensaje("Éxito", mensaje)
            # Limpiar campos
            self.txt_nombre_doctor.clear()
            self.txt_apellido_doctor.clear()
            self.txt_dni_doctor.clear()
            self.txt_especialidad_doctor.clear()
            self.actualizar_lista_hospitales()
        else:
            self.mostrar_mensaje("Error", mensaje)

    def mostrar_mensaje(self, titulo, mensaje):
        """Mostrar mensaje emergente"""
        QMessageBox.information(None, titulo, mensaje)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(
            QCoreApplication.translate("MainWindow", u"Sistema de Informaci\u00f3n Hospitalaria", None))
        self.action_buscar_doctor.setText(QCoreApplication.translate("MainWindow", u"Buscar Doctor", None))
        self.label_titulo.setText(QCoreApplication.translate("MainWindow",
                                                             u"<html><head/><body><p align=\"center\"><span style=\" font-size:16pt; font-weight:600;\">SISTEMA DE INFORMACI\u00d3N HOSPITALARIA</span></p></body></html>",
                                                             None))
        self.groupBox_busqueda.setTitle(QCoreApplication.translate("MainWindow", u"B\u00fasqueda de Doctores", None))
        self.label_dni.setText(QCoreApplication.translate("MainWindow", u"DNI del Doctor:", None))
        self.txt_dni.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Ingrese el DNI a buscar...", None))
        self.btn_buscar.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.btn_limpiar.setText(QCoreApplication.translate("MainWindow", u"Limpiar", None))
        self.btn_listar_todos.setText(QCoreApplication.translate("MainWindow", u"Listar Todos", None))
        self.label_resultados.setText(
            QCoreApplication.translate("MainWindow", u"Resultados de la B\u00fasqueda:", None))
        self.lbl_estado.setText(QCoreApplication.translate("MainWindow", u"Ingrese un DNI para buscar doctor", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_busqueda),
                                  QCoreApplication.translate("MainWindow", u"B\u00fasqueda", None))
        self.groupBox_hospital.setTitle(QCoreApplication.translate("MainWindow", u"Agregar Nuevo Hospital", None))
        self.label_nombre_hospital.setText(QCoreApplication.translate("MainWindow", u"Nombre del Hospital:", None))
        self.txt_nombre_hospital.setPlaceholderText(
            QCoreApplication.translate("MainWindow", u"Ingrese el nombre del hospital...", None))
        self.btn_agregar_hospital.setText(QCoreApplication.translate("MainWindow", u"Agregar Hospital", None))
        self.groupBox_doctor.setTitle(QCoreApplication.translate("MainWindow", u"Agregar Nuevo Doctor", None))
        self.label_nombre_doctor.setText(QCoreApplication.translate("MainWindow", u"Nombre:", None))
        self.txt_nombre_doctor.setPlaceholderText(
            QCoreApplication.translate("MainWindow", u"Nombre del doctor...", None))
        self.label_apellido_doctor.setText(QCoreApplication.translate("MainWindow", u"Apellido:", None))
        self.txt_apellido_doctor.setPlaceholderText(
            QCoreApplication.translate("MainWindow", u"Apellido del doctor...", None))
        self.label_dni_doctor.setText(QCoreApplication.translate("MainWindow", u"DNI:", None))
        self.txt_dni_doctor.setPlaceholderText(QCoreApplication.translate("MainWindow", u"DNI del doctor...", None))
        self.label_especialidad_doctor.setText(QCoreApplication.translate("MainWindow", u"Especialidad:", None))
        self.txt_especialidad_doctor.setPlaceholderText(
            QCoreApplication.translate("MainWindow", u"Especialidad m\u00e9dica...", None))
        self.label_hospital_doctor.setText(QCoreApplication.translate("MainWindow", u"Hospital:", None))
        self.btn_agregar_doctor.setText(QCoreApplication.translate("MainWindow", u"Agregar Doctor", None))
        self.groupBox_lista_hospitales.setTitle(
            QCoreApplication.translate("MainWindow", u"Hospitales Registrados", None))
        self.btn_actualizar_lista.setText(QCoreApplication.translate("MainWindow", u"Actualizar Lista", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_gestion),
                                  QCoreApplication.translate("MainWindow", u"Gesti\u00f3n", None))
        self.menu_doctores.setTitle(QCoreApplication.translate("MainWindow", u"Doctores", None))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())