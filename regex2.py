import re

#must be first 3 letters and then 3 numbers (regex validation)
bonus_codes = "ABC123, bonus445, alm222, bonus222"

#[A-Z][a-z] trying to find where we have 3 letters in a row
#\d{3} trying to find 3 numbers in a row
pattern = r"\b[A-Za-z]{3}\d{3}\b"

product_codes = re.findall(pattern, bonus_codes)

print(product_codes)

#Regex for username validation where it should have maximum 5 letters and 2 numbers
username_pattern = r"[A-Za-z]{1,5}\d{2,}"
username = "almin2005"

username_check = re.match(username_pattern, username)
if username_check:
    print(username_check.group())