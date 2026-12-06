
waypoint_pattern: str = "roygbv"

def get_input(file_path: str) -> str:
    with open(file_path) as f:
        data = f.read()
    return data


def distance_to_waypoint(waypoint: str, current_position: int) -> tuple[int, int]:
    # returns a tuple of (distance to waypoint, new position)
    distance: int = 0
    while distance < len(waypoint_pattern) + 1:
        current_position += 1
        distance += 1
        if current_position >= len(waypoint_pattern):
            current_position = 0
        if waypoint == waypoint_pattern[current_position]:
            return (distance, current_position)

    raise ValueError(f"Waypoint '{waypoint}' not found in pattern")


def rearrange_input(input: str) -> str:
    # maximize the distance traveled by rearranging the input, all r's first, then v, b, g, y o in order
    order = "rvbgyo"
    rearranged = ""
    for char in order:
        rearranged += char * input.count(char)
    return rearranged


def main() -> None:
    input = get_input("src/d2/input.txt")
    distance_traveled: int = 0
    position: int = 0
    new_input = rearrange_input(input)

    for char in new_input:
        distance, position = distance_to_waypoint(char, position)
        distance_traveled += distance
    print(distance_traveled)
