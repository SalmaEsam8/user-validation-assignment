import re
from typing import Optional

class UserValidation:
    @staticmethod
    def validate_email(email: Optional[str]) -> bool:
        if not email or not isinstance(email, str):
            return False
        if " " in email:
            return False
        pattern = r'^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        return bool(re.fullmatch(pattern, email))

    @staticmethod
    def validate_username(username: Optional[str]) -> bool:
        if not username or not isinstance(username, str):
            return False
        pattern = r'^[A-Za-z0-9_]{3,20}$'
        return bool(re.fullmatch(pattern, username))

    @staticmethod
    def validate_phone_number(phone: Optional[str]) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        if not phone.isdigit():
            return False
        local = r'^0(10|11|12|15)\d{8}$'
        intl = r'^20(10|11|12|15)\d{8}$'
        return bool(re.fullmatch(local, phone) or re.fullmatch(intl, phone))

    @staticmethod
    def validate_national_id(national_id: Optional[str]) -> bool:
        if not national_id or not isinstance(national_id, str):
            return False
        if not national_id.isdigit() or len(national_id) != 14:
            return False
        if national_id[0] not in ('2', '3'):
            return False
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        gov = int(national_id[7:9])
        if not (1 <= month <= 12 and 1 <= day <= 31 and 1 <= gov <= 88):
            return False
        return True


# 👇 خلي الجزء ده برا الكلاس تمامًا، بعد آخر سطر فيه
if __name__ == "__main__":
    print(UserValidation.validate_email("user@mail.com"))          # True
    print(UserValidation.validate_username("salma_123"))           # True
    print(UserValidation.validate_phone_number("01012345678"))     # True
    print(UserValidation.validate_national_id("29812251234567"))   # True

    print(UserValidation.validate_email("user mail.com"))           # False
    print(UserValidation.validate_username("ab"))                   # False
    print(UserValidation.validate_phone_number("01800000000"))      # False
    print(UserValidation.validate_national_id("19813253234567"))    # False
