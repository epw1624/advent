from pathlib import Path

INPUT_DIRECTORY_PATH = Path(__file__).resolve().parent.parent / "inputs"

def puzzle_input_as_lines(filename):
    return (INPUT_DIRECTORY_PATH / filename).read_text(encoding="utf-8").splitlines()