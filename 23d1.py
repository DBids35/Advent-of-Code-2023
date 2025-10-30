def get_raw_input() -> list[str]:
	with open("23d1.txt", "r") as file:
		return [x for x in file.read().splitlines()]
	
def item_to_cali(item):
	cleaned_string = ''.join([char for char in item if char.isdigit()])
	return int(f"{cleaned_string[0]}{cleaned_string[-1]}")

input = get_raw_input()

print(sum([item_to_cali(item) for item in input]))