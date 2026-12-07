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

    result = {apply_button(button, 0) for button in buttons}
    working_set = result.copy()

    # Start with working_set containing all the results from single-button presses
    # For each value in the set, apply each button to it and see if it creates a new
    # result. Add the new result to a fresh working set, and to the overall result
    # set. Keep going until our working_set produces no new values.
    while working_set:
        new_working_set = set()
        for value in working_set:
            for button in buttons:
                press = apply_button(button, value)
                if press < 10000 and press not in result: # Ignore result with 5+ digits
                    result.add(press)
                    new_working_set.add(press)
        working_set = new_working_set

    print(sum(result))
