import re
with open("logs/error.logs", "r") as file:
    files = file.readlines()
    date_pattern = r" \d{2}:\d{2}:\d{2}"
    total_time = 0
    for line in files:
        match = re.findall(date_pattern, line)
        match = match[0].strip()
        lines_length = len(files) - 1
        time_parts = match.split(":")
        hours_in_seconds = int(time_parts[0]) * 60 * 60
        minutes_in_seconds = int(time_parts[1]) * 60
        seconds = int(time_parts[2])
        all_time = hours_in_seconds + minutes_in_seconds + seconds
        leave_free_time = files[0]
        leave_free_time = re.findall(date_pattern, leave_free_time)
        leave_free_time = leave_free_time[0].strip()
        leave_free_time = leave_free_time.split(":")
        leave_free_time_hours = int(leave_free_time[0]) * 60 * 60
        leave_free_time_minutes = int(leave_free_time[1]) * 60
        leave_free_time_seconds = int(leave_free_time[2])
        leave_free_time_all = leave_free_time_hours + leave_free_time_minutes + leave_free_time_seconds
        free_time_out = all_time - leave_free_time_all
    total_time += free_time_out
    print(total_time / lines_length)
