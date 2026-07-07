import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QSystemTrayIcon, QMenu, QAction
from PyQt5.QtGui import QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("برنامه من")
        self.setGeometry(300, 300, 400, 300)

        # ساخت آیکون سیستم تری
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon('/path/to/your/icon.png'))

        # ساخت منو برای آیکون
        tray_menu = QMenu()

        # اضافه کردن گزینه‌ها به منو
        show_action = QAction("نمایش", self)
        show_action.triggered.connect(self.show)

        quit_action = QAction("خروج", self)
        quit_action.triggered.connect(app.quit)

        tray_menu.addAction(show_action)
        tray_menu.addAction(quit_action)

        # تنظیم منو روی آیکون
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()

        # واکنش به کلیک روی آیکون
        self.tray_icon.activated.connect(self.tray_icon_activated)

    def tray_icon_activated(self, reason):
        # کد مربوط به کلیک روی آیکون
        if reason == QSystemTrayIcon.DoubleClick:
            self.show()

    def closeEvent(self, event):
        # حداقل کردن به سیستم تری به جای بستن کامل
        event.ignore()
        self.hide()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())