from time import sleep
import sqlite3
from mendeleev import element
from googletrans import Translator

# def translator_func(text):
#     translator = Translator()
#     text = text
#     try:
#         translated = translator.translate(text, src="en" ,dest='fa')  # 'fa' کد زبان فارسی است
#         translated = translated.text
#     except:
#         translated = "No data"
#     return translated
#
# def element_info(atomic_number):
#     try:
#     # دریافت عدد اتمی از کاربر (فرض بر این است که ورودی معتبر است)
#         atomic_number = atomic_number
#         # دریافت اطلاعات عنصر با استفاده از عدد اتمی
#         el = element(atomic_number)
#         # استخراج اطلاعات مورد نظر
#         uses = getattr(el, 'uses', 'اطلاعات موجود نیست')
#         num_isotopes = len(el.isotopes) if el.isotopes is not None else 0
#         try:
#             first_ionization_energy = el.ionization_energies[0]
#         except (AttributeError, IndexError):
#             first_ionization_energy = 'اطلاعات موجود نیست'
#         # ساخت دیکشنری حاوی مشخصات عنصر
#         el_info = {
#             "نام": el.name,
#             "نماد شیمیایی": el.symbol,
#             "توضیحات": translator_func(el.description),
#             "عدد اتمی": el.atomic_number,
#             "عدد جرمی": el.atomic_weight,
#             "دوره": el.period,
#             "تعداد ایزوتوپ‌ها": num_isotopes,
#             "آرایش الکترونی": el.ec,
#             "الکترونگاتیوی": el.en_pauling,
#             "محل کشف":el.discovery_location,
#             "سال کشف":el.discovery_year,
#             "چگالی": el.density,
#             "رادیو‌اکتیوی": el.is_radioactive,
#             "نقطه ذوب": el.melting_point,
#             "نقطه جوش": el.boiling_point,
#             "کاربردها": translator_func(uses),
#         }
#         # چاپ مشخصات عنصر
#         element_information = ""
#         for key, value in el_info.items():
#             if value != "None":
#                 element_information += f"{key}: {value}\n"
#         return element_information
#     except:
#         sleep(10)
#         pass
#
#
# if __name__ == "__main__":
#     print(element_info())
import sqlite3
from mendeleev import element
from googletrans import Translator
from typing import Dict, Optional, List
import time
from tqdm import tqdm
import random


class PeriodicTableDatabase:
    def __init__(self, db_name: str = 'chemical_elements.db'):
        """
        راه‌اندازی کلاس و ایجاد اتصال به پایگاه داده

        Args:
            db_name (str): نام فایل پایگاه داده
        """
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.translator = Translator()
        self.translation_retries = 3  # تعداد تلاش‌های مجدد برای ترجمه
        self.base_delay = 2  # تأخیر پایه بین درخواست‌ها (ثانیه)
        self.create_table()

    def create_table(self):
        """ایجاد جدول عناصر در صورت عدم وجود"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS elements (
                id INTEGER PRIMARY KEY,
                name TEXT,
                symbol TEXT UNIQUE,
                description TEXT,
                atomic_number INTEGER,
                atomic_weight REAL,
                period INTEGER,
                num_isotopes INTEGER,
                electron_configuration TEXT,
                electronegativity REAL,
                discovery_location TEXT,
                discovery_year INTEGER,
                density REAL,
                radioactive INTEGER,
                melting_point REAL,
                boiling_point REAL,
                uses TEXT,
                processing_status INTEGER DEFAULT 0
            )
        ''')
        self.conn.commit()

    def get_processed_elements(self) -> List[str]:
        """
        دریافت لیست عناصری که قبلاً پردازش شده‌اند

        Returns:
            List[str]: لیست نمادهای شیمیایی پردازش شده
        """
        self.cursor.execute("SELECT symbol FROM elements WHERE processing_status = 1")
        return [row[0] for row in self.cursor.fetchall()]



    def get_element_info(self, symbol: str) -> Optional[Dict]:
        """
        دریافت و ترجمه اطلاعات عنصر

        Args:
            symbol (str): نماد شیمیایی عنصر

        Returns:
            Optional[Dict]: دیکشنری حاوی اطلاعات عنصر
        """
        try:
            el = element(symbol)

            # ساخت توضیحات پایه

            # ترجمه فیلدهای متنی
            print(f"\nترجمه اطلاعات عنصر {symbol}...")

            return {
                'id': el.atomic_number,
                'name': el.name,
                'symbol': el.symbol,
                'description': el.description,
                'atomic_number': el.atomic_number,
                'atomic_weight': el.atomic_weight,
                'period': el.period,
                'num_isotopes': len(el.isotopes) if el.isotopes else 0,
                'electron_configuration': str(el.ec) if el.ec else None,
                'electronegativity': el.en_pauling,
                'discovery_location': el.discovery_location,
                'discovery_year': el.discovery_year,
                'density': el.density,
                'radioactive': 1 if el.is_radioactive else 0,
                'melting_point': el.melting_point,
                'boiling_point': el.boiling_point,
                'uses': el.uses
            }
        except Exception as e:
            print(f"خطا در دریافت اطلاعات عنصر {symbol}: {str(e)}")
            return None

    def insert_element(self, element_data: Dict):
        """
        درج اطلاعات عنصر در پایگاه داده

        Args:
            element_data (Dict): دیکشنری حاوی اطلاعات عنصر
        """
        try:
            self.cursor.execute('''
                INSERT OR REPLACE INTO elements (
                    id, name, symbol, description, atomic_number, atomic_weight,
                    period, num_isotopes, electron_configuration, electronegativity,
                    discovery_location, discovery_year, density, radioactive,
                    melting_point, boiling_point, uses, processing_status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            ''', (
                element_data['id'], element_data['name'], element_data['symbol'],
                element_data['description'], element_data['atomic_number'],
                element_data['atomic_weight'], element_data['period'],
                element_data['num_isotopes'], element_data['electron_configuration'],
                element_data['electronegativity'], element_data['discovery_location'],
                element_data['discovery_year'], element_data['density'],
                element_data['radioactive'], element_data['melting_point'],
                element_data['boiling_point'], element_data['uses']
            ))
            self.conn.commit()
            print(f"اطلاعات عنصر {element_data['symbol']} با موفقیت ذخیره شد.")
        except Exception as e:
            print(f"خطا در ذخیره اطلاعات عنصر {element_data['symbol']}: {str(e)}")

    def process_all_elements(self):
        """پردازش تمام عناصر جدول تناوبی"""
        # دریافت لیست عناصر پردازش شده
        processed_elements = self.get_processed_elements()

        # ایجاد لیست تمام عناصر از 1 تا 118
        all_elements = []
        for atomic_number in range(1, 119):
            try:
                el = element(atomic_number)
                all_elements.append(el.symbol)
            except:
                continue

        # حذف عناصر پردازش شده از لیست
        elements_to_process = [symbol for symbol in all_elements if symbol not in processed_elements]

        print(f"تعداد {len(elements_to_process)} عنصر برای پردازش باقی مانده است.")

        # پردازش عناصر باقیمانده با نوار پیشرفت
        for symbol in tqdm(elements_to_process, desc="پردازش عناصر"):
            print(f"\nپردازش عنصر {symbol}...")
            element_data = self.get_element_info(symbol)
            if element_data:
                self.insert_element(element_data)
            else:
                print(f"رد کردن عنصر {symbol} به دلیل خطا در دریافت اطلاعات")

    def close(self):
        """بستن اتصال به پایگاه داده"""
        self.conn.close()


def main():
    """تابع اصلی برنامه"""
    print("شروع پردازش عناصر جدول تناوبی...")

    db = PeriodicTableDatabase()
    try:
        db.process_all_elements()
        print("\nپردازش تمام عناصر با موفقیت به پایان رسید.")
    except KeyboardInterrupt:
        print("\nپردازش توسط کاربر متوقف شد.")
    except Exception as e:
        print(f"\nخطا در پردازش: {str(e)}")
    finally:
        db.close()


if __name__ == "__main__":
    choice = input("do u want to create table again? (Y/n) :  ").strip()
    if choice == "Y":
        main()