'''
get an input of the final number
take total number subtract by 165
cal the month by dividing it by 100 then round it to the lower nearest number
cal the day by diving it by 100 then getting the remainder
'''

# Get input from user
final_number = int(input("Enter the final number: "))

# Subtract 165 from the total
total = final_number - 165

# Calculate month by dividing by 100 and rounding down
month = int(total // 100)

# Calculate day by dividing by 100 and getting the remainder
day = int(total % 100)

# Display results
print(f"\nResults:")
print(f"Total after subtraction: {total}")
print(f"Month: {month}")
print(f"Day: {day}")
