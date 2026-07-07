# import sqlite3
# import time
# from googletrans import Translator
# def update_columns_in_db(db_name: str = "chemical_elements.db"):
#     # این تابع بدون تغییر می‌ماند
#     """
#         این تابع تمام ردیف‌های جدول 'elements' را دریافت کرده و ستون‌های
#         'description' و 'uses' را به‌روزرسانی می‌کند.
#         """
#     # برقراری اتصال به پایگاه داده
#     conn = sqlite3.connect(db_name)
#     cursor = conn.cursor()
#     # دریافت تمام ردیف‌ها به همراه ستون‌های id، description و uses
#     cursor.execute("SELECT id, description, uses FROM elements")
#     rows = cursor.fetchall()
#     # حلقه برای پردازش هر ردیف از جدول
#     for row in rows:
#         elem_id, description, uses = row
#         # اعمال تغییرات مورد نظر روی ستون‌های description و uses
#         # در اینجا یک متن "- بروزرسانی شده" به انتهای متن موجود اضافه می‌شود.
#         new_description = description + " - بروزرسانی شده" if description else "بروزرسانی شده"
#         new_uses = uses + " - بروزرسانی شده" if uses else "بروزرسانی شده"
#         # اجرای کوئری UPDATE برای به‌روزرسانی ردیف مربوط بر اساس id
#         cursor.execute("""
#                 UPDATE elements
#                 SET description = ?, uses = ?
#                 WHERE id = ?
#             """, (new_description, new_uses, elem_id))
#         # ذخیره تغییرات در پایگاه داده
#         conn.commit()
#         # افزودن تأخیر برای جلوگیری از بار زیاد روی پایگاه داده (اختیاری)
#         time.sleep(0.5)
#     # بستن اتصال به پایگاه داده
#     conn.close()
#     print("به‌روزرسانی تمام ردیف‌ها تکمیل شد.")
#
#
# def translate_by_googletranslate(text: str) -> str:
#     from deep_translator import GoogleTranslator
#     text = "Hello, how are you?"
#     persian_text = GoogleTranslator(source="en", target="fa").translate(text)
#     return persian_text





# print("translated")

# if __name__ == "__main__":
#     update_columns_in_db()


import sqlite3
import time
import threading
from googletrans import Translator

def translate_text(text: str, dest_language='fa') -> str:
    """
    این تابع متن ورودی را با استفاده از Google Translate به زبان مقصد ترجمه می کند.

    Args:
        text: متن برای ترجمه.
        dest_language: زبان مقصد برای ترجمه (به طور پیش فرض 'fa' برای فارسی).

    Returns:
        متن ترجمه شده.
    """
    translator = Translator()
    try:
        translated = translator.translate(text, dest=dest_language)
        return translated.text
    except Exception as e:
        print(f"خطا در ترجمه متن '{text}': {e}")
        return text  # در صورت خطا، متن اصلی را برگردانید

def update_row(db_name: str, elem_id: int, description: str, uses: str):
    """
    این تابع یک ردیف مشخص در جدول 'elements' را با ترجمه description و uses به‌روزرسانی می‌کند.

    Args:
        db_name: نام پایگاه داده.
        elem_id: شناسه ردیف برای به‌روزرسانی.
        description: متن description برای ترجمه و به‌روزرسانی.
        uses: متن uses برای ترجمه و به‌روزرسانی.
    """
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    try:
        translated_description = translate_text(description, dest_language='fa')
        translated_uses = translate_text(uses, dest_language='fa')

        cursor.execute("""
            UPDATE elements
            SET description = ?, uses = ?
            WHERE id = ?
        """, (translated_description, translated_uses, elem_id))
        conn.commit()
        print(f"ردیف با شناسه {elem_id} به‌روزرسانی شد.")
    except sqlite3.Error as e:
        conn.rollback()
        print(f"خطا در به‌روزرسانی ردیف با شناسه {elem_id}: {e}")
    finally:
        conn.close()


def update_columns_in_db_threaded(db_name: str = "chemical_elements.db", num_threads: int = 5):
    """
    این تابع تمام ردیف‌های جدول 'elements' را به‌صورت موازی با استفاده از تردها
    دریافت کرده و ستون‌های 'description_fa' و 'uses_fa' را به‌روزرسانی می‌کند.

    Args:
        db_name: نام پایگاه داده.
        num_threads: تعداد تردها برای استفاده در دانلود همزمان.
    """
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("SELECT id, description, uses FROM elements")
    rows = cursor.fetchall()
    conn.close() # بستن کانکشن اصلی برای جلوگیری از مشکلات قفل شدن

    threads = []
    for row in rows:
        elem_id, description, uses = row
        thread = threading.Thread(target=update_row, args=(db_name, elem_id, description, uses))
        threads.append(thread)
        thread.start()
        print(f"شروع به‌روزرسانی ردیف {elem_id} در ترد جداگانه...")
        if len(threads) >= num_threads: # محدود کردن تعداد تردها برای جلوگیری از فشار زیاد
            for thread_to_join in threads:
                thread_to_join.join()
            threads = [] # پاکسازی لیست تردها برای دسته بعدی

    # صبر کردن برای اتمام ترد های باقی مانده
    if threads:
        for thread_to_join in threads:
            thread_to_join.join()

    print("به‌روزرسانی تمام ردیف‌ها با استفاده از تردها به پایان رسید.")


def translate_by_googletranslate(text: str) -> str:
    translator = Translator()
    translated = translator.translate(text, dest='fa') #Translate to Persian
    return translated.text


if __name__ == "__main__":
    start_time = time.time()
    update_columns_in_db_threaded() # استفاده از نسخه تردینگ برای به‌روزرسانی
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"زمان اجرای کل فرایند: {elapsed_time:.2f} ثانیه")