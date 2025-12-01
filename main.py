#import winreg

import PyQt6

import sys

import os

keys=["ACQ","eol","image pool path","database path" ]

current_values=[]
import sys
import winreg
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox
)
from PyQt6.QtCore import Qt


class RegistrySwapper(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Registry Key Swap Tool (Template)")
        self.resize(700, 500)

        layout = QVBoxLayout(self)


        path_row = QHBoxLayout()
        path_label = QLabel("Registry Path:")
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText(r"HKEY_LOCAL_MACHINE\SOFTWARE\Example")
        path_row.addWidget(path_label)
        path_row.addWidget(self.path_input)


        name_row = QHBoxLayout()
        name_label = QLabel("Value Name:")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("ExampleValue")
        name_row.addWidget(name_label)
        name_row.addWidget(self.name_input)


        new_row = QHBoxLayout()
        new_label = QLabel("New Value:")
        self.new_value_input = QLineEdit()
        self.new_value_input.setPlaceholderText("NewRegistryValue123")
        new_row.addWidget(new_label)
        new_row.addWidget(self.new_value_input)

        button_row = QHBoxLayout()
        button_row.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.read_btn = QPushButton("Read Current Value")
        self.read_btn.clicked.connect(self.read_value)

        self.write_btn = QPushButton("Swap/Write Value")
        self.write_btn.clicked.connect(self.write_value)

        button_row.addWidget(self.read_btn)
        button_row.addWidget(self.write_btn)

        self.log = QTextEdit()
        self.log.setReadOnly(True)

        layout.addLayout(path_row)
        layout.addLayout(name_row)
        layout.addLayout(new_row)
        layout.addLayout(button_row)
        layout.addWidget(self.log)


    def parse_registry_path(self, full_path):
        try:
            if full_path.startswith("HKEY_LOCAL_MACHINE"):
                hive = winreg.HKEY_LOCAL_MACHINE
                subkey = full_path.replace("HKEY_LOCAL_MACHINE\\", "", 1)
            elif full_path.startswith("HKEY_CURRENT_USER"):
                hive = winreg.HKEY_CURRENT_USER
                subkey = full_path.replace("HKEY_CURRENT_USER\\", "", 1)
            else:
                raise ValueError("Unsupported hive. Only HKLM & HKCU allowed.")

            return hive, subkey
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Invalid registry path:\n{e}")
            return None, None

    def read_value(self):
        path = self.path_input.text().strip()
        name = self.name_input.text().strip()

        hive, subkey = self.parse_registry_path(path)
        if not hive:
            return

        try:
            with winreg.OpenKey(hive, subkey, 0, winreg.KEY_READ) as key:
                value, vtype = winreg.QueryValueEx(key, name)
                self.log.append(f"[READ] {name} = {value}")
        except FileNotFoundError:
            self.log.append("[ERROR] Registry key or value not found.")
        except PermissionError:
            self.log.append("[ERROR] Permission Denied — run as Administrator.")
        except Exception as e:
            self.log.append(f"[ERROR] {e}")


    def write_value(self):
        path = self.path_input.text().strip()
        name = self.name_input.text().strip()
        new_value = self.new_value_input.text().strip()

        hive, subkey = self.parse_registry_path(path)
        if not hive:
            return

        if not new_value:
            self.log.append("[ERROR] No new value entered.")
            return

        try:
            with winreg.OpenKey(hive, subkey, 0, winreg.KEY_SET_VALUE) as key:
                winreg.SetValueEx(key, name, 0, winreg.REG_SZ, new_value)
                self.log.append(f"[WRITE] Set {name} = {new_value}")

        except FileNotFoundError:
            self.log.append("[ERROR] Registry path not found.")
        except PermissionError:
            self.log.append("[ERROR] Permission Denied — run as Administrator.")
        except Exception as e:
            self.log.append(f"[ERROR] {e}")


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Registry Swapper")
    win = RegistrySwapper()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

new_values=[]
