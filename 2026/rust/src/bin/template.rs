const INPUT: &str = include_str!("../../../inputs/dayXX.txt");

fn puzzle_input_as_lines(input: &str) -> Vec<&str> {
    input.lines().filter(|line| !line.is_empty()).collect()
}

fn part1(input: &str) -> u64 {
    let _lines = puzzle_input_as_lines(input);
    0
}

fn part2(input: &str) -> u64 {
    let _lines = puzzle_input_as_lines(input);
    0
}

fn main() {
    println!("Part 1: {}", part1(INPUT));
    println!("Part 2: {}", part2(INPUT));
}