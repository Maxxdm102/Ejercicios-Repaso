import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QProgressBar, QListWidget
)
from PySide6.QtCore import QTimer


class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Descarga y Lista de Tareas")

        # Barra de progreso
        self.progreso = QProgressBar()
        self.progreso.setValue(0)

        self.boton_iniciar = QPushButton("Iniciar")
        self.boton_iniciar.clicked.connect(self.iniciar_descarga)

        # --- Timer para simular descarga ---
        self.timer = QTimer()
        self.timer.timeout.connect(self.actualizar_progreso)
        self.valor = 0

        #  Lista de tareas
        self.lista = QListWidget()
        self.lista.addItems(["Tarea 1", "Tarea 2", "Tarea 3"])
        self.lista.itemDoubleClicked.connect(self.mostrar_tarea)

        # Layout principal
        layout = QVBoxLayout()
        layout.addWidget(self.progreso)
        layout.addWidget(self.boton_iniciar)
        layout.addWidget(self.lista)
        self.setLayout(layout)

    def iniciar_descarga(self):
        self.valor = 0
        self.progreso.setValue(0)
        self.timer.start(50)  # cada 50 ms aumenta 1%

    def actualizar_progreso(self):
        if self.valor < 100:
            self.valor += 1
            self.progreso.setValue(self.valor)
        else:
            self.timer.stop()

    def mostrar_tarea(self, item):
        print(f"Has hecho doble clic en {item.text()}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
