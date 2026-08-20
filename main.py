# printing current and previous sum in the range(10)

previous_number = 0

for current_number in range(10):
    total = current_number + previous_number
    print(f"Current: {current_number}, Previous: {previous_number} Sum: {total}")
    previous_number = current_number