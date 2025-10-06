# -*- coding: utf-8 -*-
import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QVBoxLayout

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ventana con etiqueta centrada")

        # Widget central
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)

        # Layout vertical
        layout = QVBoxLayout(central_widget)

        # QLabel centrado
        self.label = QLabel("Texto centrado", self)
        self.label.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.label)
        layout.setAlignment(self.label, Qt.AlignCenter)

        # Imprimir al arrancar
        print("Arrancado")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(400, 200)
    window.show()
    sys.exit(app.exec())
