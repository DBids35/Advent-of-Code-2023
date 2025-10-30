from utils import get_raw_input
import re

input = get_raw_input("d1.txt")

total = 0
for line in input:
    # find individual digit characters in line
    numbers = re.findall(r'\d', line)
    cal_value = 10* int(numbers[0]) + int(numbers[-1])
    total += cal_value

print(total)