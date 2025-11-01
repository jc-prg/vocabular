import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QPushButton, QMessageBox, QLabel, QLineEdit, QGridLayout
from edit_data import *


class TextSaverApp(QWidget):
    def __init__(self):
        super().__init__()

        # Erzeuge ein App-Fenster mit Titel und definierter Größe
        self.setWindowTitle("Jonathans LATEIN Vokabeln")
        self.setGeometry(100, 100, 400, 300)

        # Layout
        self.layout = QGridLayout()

        # Definiere Felder, in denen Daten eingegeben werden sollen
        self.fields = {
            "Vokabel": QLineEdit(),
            "Übersetzung": QLineEdit(),
            "Notizen": QTextEdit(),
        }

        # Erzeuge ein Grid aus Label und einem Eingabefeld dahinter
        for i, (label_text, line_edit) in enumerate(self.fields.items()):
            label = QLabel(label_text + ":")
            self.layout.addWidget(label, i, 0)
            self.layout.addWidget(line_edit, i, 1)

        i = len(self.fields.keys()) + 1

        # Erzeuge Button zum Speichern
        self.save_button = QPushButton("Speichern")
        self.save_button.clicked.connect(self.save_data)
        self.layout.addWidget(self.save_button, i, 1)

        i += 1
        # Erzeuge Button zum Programm beenden
        self.save_button = QPushButton("Beenden")
        self.save_button.clicked.connect(self.exit_app)
        self.layout.addWidget(self.save_button, i, 1)

        # Zeige das erzeugte Layout an
        self.setLayout(self.layout)

        # Lade Daten in die Felder
        daten = load_data()
        self.write_data(daten)


    def write_data(self, data):
        """Lade Datensatz in die Felder"""
        for key, field in self.fields.items():
            value = data.get(key, "")
            if isinstance(field, QTextEdit):
                field.setPlainText(value)
            elif isinstance(field, QLineEdit):
                field.setText(value)

    def save_data(self):
        """Sammle alle relevanten Daten und speichere sie in der Datei"""
        data = {}
        for key, field in self.fields.items():
            if hasattr(field, "toPlainText"):  # QTextEdit
                data[key] = field.toPlainText()
            else:  # QLineEdit
                data[key] = field.text()

        print("Saved data:", data)
        save_data(data)

        QMessageBox.information(self, "Gespeichert", "Die Daten wurden in '" + DATA_FILE + "' gespeichert.")

    def exit_app(self):
        sys.exit()


# --- Run the application ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TextSaverApp()
    window.show()
    sys.exit(app.exec())
