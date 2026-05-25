import random

print("HE THONG TIEP NHAN BENH NHAN")


patient_name = input(
    "Nhap ten benh nhan (Vi du: Nguyen Van A): "
)

gender = input(
    "Nhap gioi tinh (Nam/Nu): "
)

birth_year = input(
    "Nhap nam sinh bang so (Vi du: 2001): "
)

phone_number = input(
    "Nhap so dien thoai (Vi du: 0901234567): "
)

email = input(
    "Nhap email (Vi du: example@gmail.com): "
)

symptom = input(
    "Nhap trieu chung ban dau: "
)

examination_fee = input(
    "Nhap chi phi kham (Vi du: 250000): "
)

birth_year = int(birth_year)

examination_fee = float(examination_fee)

random_number = random.randint(100, 999)

patient_id = f"BN{birth_year}{random_number}"


print("THE BENH NHAN")


print(f"Ma benh nhan      : {patient_id}")
print(f"Ten benh nhan     : {patient_name}")
print(f"Gioi tinh         : {gender}")
print(f"Nam sinh          : {birth_year}")
print(f"So dien thoai     : {phone_number}")
print(f"Email             : {email}")
print(f"Trieu chung       : {symptom}")
print(f"Chi phi kham      : {examination_fee} VND")

# kiem tra kieu du lieu

print()
print(" DATA TYPE LOG")

print(f"patient_id        : {type(patient_id)}")
print(f"patient_name      : {type(patient_name)}")
print(f"gender            : {type(gender)}")
print(f"birth_year        : {type(birth_year)}")
print(f"phone_number      : {type(phone_number)}")
print(f"email             : {type(email)}")
print(f"symptom           : {type(symptom)}")
print(f"examination_fee   : {type(examination_fee)}")