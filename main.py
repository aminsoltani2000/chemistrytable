import sys
from GUI_config import Ui_MainWindow
from element_information import read_data_from_db_filtered_atomic_number
from PyQt5 import QtWidgets, QtCore, QtGui

class SecondWindow(QtWidgets.QWidget):
    def __init__(self, button_name, button_text):
        super().__init__()
        # تنظیم عنوان پنجره
        self.setWindowTitle(f'اطلاعات عنصر : {button_text.strip()[-1:-3:-1][::-1]}')
        # ثابت کردن اندازه پنجره
        self.setFixedSize(1200, 800)
        # تنظیم جهت کلی پنجره به راست به چپ
        self.setLayoutDirection(QtCore.Qt.RightToLeft)

        # دریافت اطلاعات عنصر (تابع element_info باید تعریف شده باشد)
        try:
            print("16556561")

            element_data = read_data_from_db_filtered_atomic_number(atomic_number_filter=int(button_text[0:3].strip()))
        except:
            print("154454511")

            element_data = "متاسفانه اطلاعاتی برای این عنصر یافت نشد." # پیام خطا برای حالت عدم وجود اطلاعات

        # **تبدیل متن ساده به Rich Text برای استایل دهی عنوان ها**
        if element_data != "متاسفانه اطلاعاتی برای این عنصر یافت نشد.": # فقط اگر داده وجود دارد استایل دهی انجام شود
            rich_text_data = ""
            lines = element_data.split('\n') # جدا کردن خطوط متن
            for line in lines:
                if ":" in line: # بررسی اینکه خط شامل عنوان و مقدار است
                    parts = line.split(":", 1) # جدا کردن عنوان و مقدار (فقط اولین ":")
                    title = parts[0].strip() + ":" # عنوان (مثلا "نام:")
                    value = parts[1].strip() if len(parts) > 1 else "" # مقدار (مثلا "کربن")
                    rich_text_data += f"<p><b><font color='blue'>{title}</font></b> {value}</p>" # ساخت پاراگراف Rich Text
                else: # اگر خط عنوان:مقدار نیست، به عنوان پاراگراف ساده در نظر بگیر
                    rich_text_data += f"<p>{line}</p>" # برای خطوط بدون عنوان، استایل خاصی اعمال نشود
            element_data = rich_text_data # جایگزینی متن ساده با Rich Text

        # ایجاد برچسب برای نمایش اطلاعات عنصر
        label = QtWidgets.QLabel(element_data) # حالا label با Rich Text مقداردهی می شود
        # تنظیم جهت برچسب به راست به چپ
        label.setLayoutDirection(QtCore.Qt.RightToLeft)
        # تراز متن داخل برچسب (راست‌چین برای محتوا)
        label.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
        # تنظیم فونت و اندازه متن
        font = QtGui.QFont("B Nazanin", 18)  # می‌توانید نام فونت و اندازه را تغییر دهید
        label.setFont(font)
        # فعال کردن شکست خودکار خطوط و تنظیم فاصله‌های داخلی
        label.setWordWrap(True)
        label.setContentsMargins(15, 15, 15, 15) # افزایش حاشیه های داخلی label
        # فعال کردن قابلیت انتخاب متن با ماوس
        label.setTextInteractionFlags(QtCore.Qt.TextSelectableByMouse) # اضافه شده - قابلیت کپی متن
        # تنظیم استایل شیت برای QLabel -  برای زیبایی بیشتر
        label.setStyleSheet("""
            QLabel {
                line-height: 250%; /* افزایش فاصله بین خطوط */
                padding: 10px;      /* فاصله داخلی بیشتر */
                border: 1px solid #d4d4d4; /*  حاشیه نازک خاکستری */
                border-radius: 5px;   /* گرد کردن گوشه‌ها */
                background-color: #f9f9f9; /* رنگ پس زمینه روشن */
            }
        """)
        # ایجاد QScrollArea برای اضافه کردن اسکرول به محتوای برچسب
        scroll_area = QtWidgets.QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(label)
        scroll_area.setStyleSheet("QScrollArea { background-color: white; border: none; }") # پس زمینه سفید برای scrollArea
        # ایجاد لایه و اضافه کردن اسکرول اریا به آن
        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(scroll_area)
        layout.setContentsMargins(30, 30, 30, 30) # افزایش حاشیه های layout
        layout.setSpacing(15) # افزایش فاصله بین اجزا در layout
        self.setLayout(layout)
        # استایل کلی پنجره (اختیاری - در صورت نیاز می توانید فعال کنید)
        self.setStyleSheet("""
            SecondWindow {
                background-color: #f0f0f0; /* رنگ پس زمینه کلی پنجره */
            }
        """)
class MainApp(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.connect_buttons()
    def connect_buttons(self):
        print("113")

        for widget in self.centralwidget.findChildren(QtWidgets.QPushButton):
            widget.clicked.connect(
                lambda checked, btn=widget: self.open_new_window(
                    btn.objectName(),
                    btn.text()  # Pass the button text as well
                )
            )
    def open_new_window(self, button_name, button_text):  # Add button_text parameter
        print("114")

        self.new_window = SecondWindow(button_name, button_text)
        self.new_window.show()
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)  # ایجاد یک نمونه از برنامه PyQt
    mainWin = MainApp()  # ایجاد نمونه‌ای از کلاس اصلی برنامه
    mainWin.showFullScreen()
    sys.exit(app.exec_())  # اجرای حلقه اصلی برنامه