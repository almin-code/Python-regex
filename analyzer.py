import re

with open("logs/http.logs", "r") as file:
    lines = file.readlines()

error_pattern = r"Error \d{3}"
status_pattern = r"Status \d{3}"

for line in lines:
    error_result = re.search(error_pattern, line)
    status_result = re.search(status_pattern, line)
    if error_result:
        with open("logs/error.logs", "a") as file:
            file.write(line)
    elif status_result:
        with open("logs/success.logs", "a") as file:
            file.write(line)