import random
from datetime import date, timedelta


def generate_birth_date():
    start = date(2000, 1, 1)
    end = date(2006, 12, 31)

    days = (end - start).days
    return start + timedelta(days=random.randint(0, days))


def calculate_age(birth_date):
    today = date.today()

    return (
        today.year - birth_date.year
        - ((today.month, today.day)
           < (birth_date.month, birth_date.day))
    )


def generate_student(student_id):
    birth_date = generate_birth_date()

    grades = [
        round(random.uniform(0, 20), 2)
        for _ in range(3)
    ]

    average = sum(grades) / len(grades)

    return {
        "student_id": student_id,
        "birth_date": birth_date,
        "age": calculate_age(birth_date),
        "grades": grades,
        "average": round(average, 2)
    }


def generate_students(number=10):
    return [
        generate_student(student_id)
        for student_id in range(1, number + 1)
    ]