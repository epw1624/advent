use std::collections::HashMap;

const INPUT: &str = include_str!("../../../inputs/day01.txt");

fn puzzle_input_as_lines(input: &str) -> Vec<u64> {
    let input_as_strs: Vec<&str> = input.lines().filter(|line| !line.is_empty()).collect();
    input_as_strs.iter().map(|id| id.parse().unwrap()).collect()
}

fn part1(input: &str) -> u64 {
    let lines = puzzle_input_as_lines(input);
    let id_counts = lines
        .iter()
        .copied()
        .fold(HashMap::new(), |mut map, val|{
            map.entry(val)
                .and_modify(|frq|*frq+=1)
                .or_insert(1);
            map
        });
    let mut vector_of_tuples: Vec<(_, _)> = id_counts.iter().collect();
    vector_of_tuples.sort_by(|(_k1, v1), (_k2, v2)| v2.cmp(v1));
    vector_of_tuples
        .iter()
        .take(3)
        .map(|(k, _v)| **k)
        .product()
}

fn part2(input: &str) -> u64 {
    let lines = puzzle_input_as_lines(input);
    let id_counts = lines
        .iter()
        .copied()
        .fold(HashMap::new(), |mut map, val|{
            map.entry(val)
                .and_modify(|frq|*frq+=1)
                .or_insert(1);
            map
        });
    let mut vector_of_tuples: Vec<(_, _)> = id_counts.iter().collect();
    vector_of_tuples.sort_by(|(_k1, v1), (_k2, v2)| v1.cmp(v2));
    vector_of_tuples
        .iter()
        .take(3)
        .map(|(k, _v)| **k)
        .product()
}

fn main() {
    println!("Part 1: {}", part1(INPUT));
    println!("Part 2: {}", part2(INPUT));
}