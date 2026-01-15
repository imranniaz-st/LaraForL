import sys
import subprocess
import webbrowser
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QFileDialog,
    QListWidget, QMessageBox, QLabel, QHBoxLayout
)
from backend import php_manager, project_manager

# Keep track of running servers per project
running_servers = {}

class DevTool(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Laravel Linux Dev Tool")
        self.setGeometry(200, 200, 900, 600)

        layout = QVBoxLayout()

        # PHP Versions
        self.php_label = QLabel("Detected PHP Versions:")
        layout.addWidget(self.php_label)
        self.php_list = QListWidget()
        layout.addWidget(self.php_list)
        self.refresh_php()

        # Projects
        layout.addWidget(QLabel("Projects:"))
        self.project_list = QListWidget()
        layout.addWidget(self.project_list)
        self.refresh_projects()

        # Buttons layout
        btn_layout = QHBoxLayout()

        self.add_btn = QPushButton("Add Folder")
        self.add_btn.clicked.connect(self.add_folder)
        btn_layout.addWidget(self.add_btn)

        self.start_btn = QPushButton("Start Project")
        self.start_btn.clicked.connect(self.start_server)
        btn_layout.addWidget(self.start_btn)

        self.stop_btn = QPushButton("Stop Project")
        self.stop_btn.clicked.connect(self.stop_server)
        btn_layout.addWidget(self.stop_btn)

        self.open_btn = QPushButton("Open in Browser")
        self.open_btn.clicked.connect(self.open_browser)
        btn_layout.addWidget(self.open_btn)

        layout.addLayout(btn_layout)

        # Status label
        self.status_label = QLabel("")
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def refresh_php(self):
        self.php_list.clear()
        for php in php_manager.detect_php_versions():
            self.php_list.addItem(f"{php['version']} ({php['path']})")

    def refresh_projects(self):
        self.project_list.clear()
        for p in project_manager.get_projects():
            status = "Laravel" if p['laravel'] else "Folder"
            running = "🟢 Running" if p['path'] in running_servers else "🔴 Stopped"
            self.project_list.addItem(f"{status}: {p['path']} [{running}]")

    def add_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            added = project_manager.add_project(folder)
            if not added:
                QMessageBox.information(self, "Info", "Project already added!")
            self.refresh_projects()

    def start_server(self):
        selected = self.project_list.currentItem()
        if selected:
            path = selected.text().split(": ")[1].split(" [")[0]
            php_bin = "/usr/bin/php"
            port = 8000
            if path in running_servers:
                QMessageBox.information(self, "Info", "Server already running!")
                return
            # Start Laravel server
            proc = subprocess.Popen(f"{php_bin} artisan serve --host=127.0.0.1 --port={port}",
                                    shell=True, cwd=path)
            running_servers[path] = proc
            self.status_label.setText(f"✅ Server started for {path} at http://127.0.0.1:{port}")
            self.refresh_projects()
        else:
            QMessageBox.warning(self, "Server", "Select a project first!")

    def stop_server(self):
        selected = self.project_list.currentItem()
        if selected:
            path = selected.text().split(": ")[1].split(" [")[0]
            if path in running_servers:
                proc = running_servers[path]
                proc.terminate()
                proc.wait()
                del running_servers[path]
                self.status_label.setText(f"🛑 Server stopped for {path}")
            else:
                self.status_label.setText("❌ Server not running!")
            self.refresh_projects()
        else:
            QMessageBox.warning(self, "Server", "Select a project first!")

    def open_browser(self):
        selected = self.project_list.currentItem()
        if selected:
            path = selected.text().split(": ")[1].split(" [")[0]
            if path in running_servers:
                url = "http://127.0.0.1:8000"
                webbrowser.open(url)
                self.status_label.setText(f"🌐 Opened {url} in browser")
            else:
                QMessageBox.warning(self, "Browser", "Start the server first!")
        else:
            QMessageBox.warning(self, "Browser", "Select a project first!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DevTool()
    window.show()
    sys.exit(app.exec())
