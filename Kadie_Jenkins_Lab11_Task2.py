class EmailFormatError(Exception):
    def __init__(self, message="Please enter a valid email address."):
        self.message = message

def is_valid_email(email: str):
    try:
        username, domain = email.split('@')
        if username[0].isalpha() and domain == "student.gsu.edu":
            return True
        else:
            raise EmailFormatError
    except (EmailFormatError):
        return False



# Example usage
print(is_valid_email("kjenkins60@student.gsu.edu"))  # Should return True
print(is_valid_email("127wayvdreamwish@student.gsu.edu"))   # Should raise EmailFormatError and return False
print(is_valid_email("got7@riize.com"))  # Should raise EmailFormatError and return False
