import re

ourNumbers = "12345"

pattern = r"^\d+$"

if re.match(pattern, ourNumbers):
    print("This is numbers")
else:
    print("There isn't numbers")


sentence = "Ilovepython"
string_pattern = r"^[A-Za-z ]+$"
if re.match(string_pattern, sentence):
    print("This is a letters")
else:
    print("There isn't letters")


sentence = "Today will rain"
large_letters_pattern = r"^[A-Z]"
if re.match(large_letters_pattern, sentence):
    print("First letter is large")
else:
    print("First letter isn't large")

phone_number_pattern = r"^38(1|2|5|9)"
phone_number = "38260555333"

phone_matching = re.match(phone_number_pattern, phone_number)

print(phone_matching)

if phone_matching:
    prefix = phone_matching.group(1)
    print(f"Number starting with 38{prefix}")