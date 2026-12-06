use std::str::FromStr;

advent_of_code::solution!(8);

#[derive(Debug, Clone, Copy, PartialEq)]
struct Point(i32, i32, i32);

// example = """162,817,812
// 57,618,57
// 906,360,560
// 592,479,940
// 352,342,300
// 466,668,158
// 542,29,236
// 431,825,988
// 739,650,466
// 52,470,668
// 216,146,977
// 819,987,18
// 117,168,530
// 805,96,715
// 346,949,466
// 970,615,88
// 941,993,340
// 862,61,35
// 984,92,344
// 425,690,689
// """

impl Point {
    fn euclidean_distance(&self, other: &Point) -> f64 {
        let dx = (self.0 - other.0) as f64;
        let dy = (self.1 - other.1) as f64;
        let dz = (self.2 - other.2) as f64;
        (dx * dx + dy * dy + dz * dz).sqrt()
    }
}

impl FromStr for Point {
    type Err = ();

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        let coords: Vec<i32> = s
            .split(',')
            .map(|part| part.trim().parse::<i32>().map_err(|_| ()))
            .collect::<Result<Vec<i32>, ()>>()?;
        if coords.len() != 3 {
            return Err(());
        }
        Ok(Point(coords[0], coords[1], coords[2]))
    }
}

fn parse_input(input: &str) -> Vec<Point> {
    input
        .lines()
        .map(|line| line.trim().parse::<Point>().unwrap())
        .collect()
}

pub fn part_one(input: &str) -> Option<u32> {
    let points = parse_input(input);
    // create a distance matrix
    let mut distance_matrix = vec![vec![0.0; points.len()]; points.len()];
    for i in 0..points.len() {
        for j in 0..points.len() {
            distance_matrix[i][j] = points[i].euclidean_distance(&points[j]);
        }
    }

    // create graph by connecting a point to its nearest neighbor
    let mut graph = vec![Vec::new(); points.len()];
    for i in 0..points.len() {
        let mut nearest_distance = f64::MAX;
        let mut nearest_index = None;
        for j in 0..points.len() {
            if i != j && distance_matrix[i][j] < nearest_distance {
                nearest_distance = distance_matrix[i][j];
                nearest_index = Some(j);
            }
        }
        if let Some(nearest) = nearest_index {
            graph[i].push(nearest);
            graph[nearest].push(i);
        }
    }

    // find 3 largest connected components
    let mut visited = vec![false; points.len()];
    let mut component_sizes = Vec::new();
    for i in 0..points.len() {
        if !visited[i] {
            let mut stack = vec![i];
            let mut size = 0;
            while let Some(node) = stack.pop() {
                if !visited[node] {
                    visited[node] = true;
                    size += 1;
                    for &neighbor in &graph[node] {
                        if !visited[neighbor] {
                            stack.push(neighbor);
                        }
                    }
                }
            }
            component_sizes.push(size);
        }
    }

    // result is the product of the sizes of the 3 largest components
    component_sizes.sort_unstable_by(|a, b| b.cmp(a));
    let result = component_sizes.iter().take(3).product::<usize>() as u32;
    Some(result)
}

pub fn part_two(input: &str) -> Option<u32> {
    None
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_part_one() {
        let result = part_one(&advent_of_code::template::read_file("examples", DAY));
        assert_eq!(result, Some(40));
    }

    #[test]
    fn test_part_two() {
        let result = part_two(&advent_of_code::template::read_file("examples", DAY));
        assert_eq!(result, None);
    }
}
