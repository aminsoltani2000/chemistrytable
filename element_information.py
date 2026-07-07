import sqlite3
import sys
import os
titles = {"name" : "نام", "symbol" : "نماد", "description" : "توضیحات", "atomic_number" : "عدد اتمی", "atomic_weight" : "عدد جرمی",
          "period" : "دوره", "num_isotopes" : "تعداد ایزوتوپ‌ها", "electron_configuration" : "آرایش الکترونی",  "electronegativity" : "الکترونگاتیوی"
    ,"discovery_location" : "محل کشف","density" : "چگالی", "radioactive" : "رادیواکتیوی", "melting_point" : "نقطه ذوب",
          "discovery_year" : "سال کشف", "boiling_point" : "نقطه جوش", "uses" : "کاربردها"}
base_dir = os.path.dirname(sys.executable) # مسیر پوشه فایل اجرایی
db_path = os.path.join(base_dir, "chemical_elements.db") # ساخت مسیر فایل پایگاه داده
print(db_path)
def read_data_from_db_filtered_atomic_number(db_name: str = "chemical_elements.db", atomic_number_filter: int = None):
    """
    این تابع اطلاعات عناصر را از جدول 'elements' فیلتر کرده و عناصری با عدد اتمی مشخص را نمایش می دهد.

    Args:
        db_name: نام پایگاه داده SQLite.
        atomic_number_filter: عدد اتمی برای فیلتر کردن عناصر. اگر None باشد، فیلتر اعمال نمی شود.
    """
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    text = ""
    print("111")

    try:
        if atomic_number_filter is not None:
            # خواندن اطلاعات بر اساس عدد اتمی مشخص شده
            cursor.execute("SELECT * FROM elements WHERE atomic_number = ?", (atomic_number_filter,))
            filtered_rows = cursor.fetchall()
            if filtered_rows:
                column_names = [description[0] for description in cursor.description]
                for row in filtered_rows:
                    print("121")

                    # نمایش نام ستون و مقدار برای هر ستون در هر ردیف
                    for i, col_name in list(enumerate(column_names))[1:-1]:
                        text += f" {titles[col_name]} : {str(row[i])} \n"
                    text += "-" * 20 + "\n"  # جداکننده بین ردیف ها
                return text
            else:
                print(f"هیچ عنصری با عدد اتمی {atomic_number_filter} یافت نشد.")
        else:
            print("لطفاً یک عدد اتمی برای فیلتر مشخص کنید.")
    except sqlite3.Error as e:
        print(f"خطا در پایگاه داده: {e}")
    finally:
        if conn:
            conn.close()
if __name__ == "__main__":
    pass
