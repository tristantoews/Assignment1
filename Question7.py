# 1. create the function to time conversion
def time_conversion_function(total_seconds):
    # 2. check if input is a non-negative number within one day
    if total_seconds < 0 or total_seconds >= 86400:
        return "ERROR: input must be between 0 and 86399 seconds"

    # 3. give the number in full hours, minutes and finally seconds
    hour_24 = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = int(total_seconds % 60)

    # 4. determine AM or PM
    AM_or_PM = "AM" if hour_24 < 12 else "PM"

    # 5. convert 0-23 range to 1-12 range
    hour_12 = hour_24 % 12
    if hour_12 == 0:
        hours_12 = 12

    # 6. return a formatted string
    return f"{hour_12} {minutes} {seconds} {AM_or_PM}"

# 6. print the converted time
print(time_conversion_function(19067 ))
