import django
import os

# Django loyihangizning settings.py ga yo‘lni ko‘rsating
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sinov.settings')  # <-- BU YERGA LOYIHA NOMINI YOZASIZ

django.setup()

from baza.models import Student
from django.db import connection

def reset_student_ids():
    print("📌 Barcha Student yozuvlari o‘chirilmoqda...")
    Student.objects.all().delete()

    print("📌 ID reset qilinmoqda...")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='baza_student';")
    connection.commit()

    print("✅ Tayyor! Endi yangi Student ID = 1 dan boshlanadi.")

if __name__ == "__main__":
    reset_student_ids()