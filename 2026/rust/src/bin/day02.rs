use std::collections::HashMap;

const INPUT: &str = include_str!("../../../inputs/day02.txt");
const COLOURS: [char; 6] = ['r', 'o', 'y', 'g', 'b', 'v'];
const COLOURS_MAX_DIST_ORDER: [char; 6] = ['r', 'v', 'b', 'g', 'y', 'o'];

fn puzzle_input_as_lines(input: &str) -> Vec<&str> {
    input.lines().filter(|line| !line.is_empty()).collect()
}

fn distance(c1: char, c2: char) -> u64 {
    let index1 = COLOURS.iter().position(|c| c == &c1).expect("unexpected char");
    let index2 = COLOURS.iter().position(|c| c == &c2).expect("unexpected char");

    if index1 == index2 {
        return 6;
    }
    else if index1 < index2 {
        return (index2 - index1).try_into().unwrap();
    }

    ((6 - index1) + index2).try_into().unwrap()
}

fn part1(input: &str) -> u64 {
    let lines = puzzle_input_as_lines(input);
    let colours = lines[0];

    let mut dist = 0;
    let mut curr = 'r';
    for c in colours.chars() {
        dist += distance(curr, c);
        curr = c;
    }

    dist
}

fn part2(input: &str) -> u64 {
    let lines = puzzle_input_as_lines(input);
    let colours = lines[0];
    let colour_counts = colours
        .chars()
        .fold(HashMap::new(), |mut map, val| {
            map.entry(val)
                .and_modify(|frq| *frq += 1)
                .or_insert(1);
            map
        });

    let mut maximized_input = String::new();
    for c in COLOURS_MAX_DIST_ORDER {
        if let Some(frq) = colour_counts.get(&c) {
            maximized_input.push_str(&String::from(c).repeat(*frq));
        }
    }
    
    let mut dist = 0;
    let mut curr = 'r';
    for c in maximized_input.chars() {
        dist += distance(curr, c);
        curr = c;
    }

    dist
}

fn main() {
    println!("Part 1: {}", part1(INPUT));
    println!("Part 2: {}", part2(INPUT));
}