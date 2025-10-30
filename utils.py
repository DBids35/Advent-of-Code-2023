def get_raw_input(file_name: str) -> list[str]:
	with open(file_name, "r") as file:
		return [x for x in file.read().splitlines()]