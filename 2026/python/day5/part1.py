from itertools import chain, product
from util import puzzle_input_as_lines

def apply_button(command, value):
    if command == "bksp":
        return value // 10
    elif command == "oct":
        return int(oct(value)[2:]) # Remove the 0o prefix
    elif "->" in command:
        a, b = command.split("->")
        return int(str(value).replace(a, b))
    elif command.startswith("/"):
        return value // int(command[-1])
    elif command.startswith("*"):
        return value * int(command[-1])
    else: # Simple button press
        return value * 10 + int(command)

if __name__ == "__main__":
    buttons = [button.strip("[]") for button in puzzle_input_as_lines("day05.txt")[0].split()]
    combinations = chain.from_iterable(product(buttons, repeat=i) for i in range(1, 4))

    results = set()
    for combo in combinations:
        result = 0
        for button in combo:
            result = apply_button(button, result)
        results.add(result)

    print(sum(results))
