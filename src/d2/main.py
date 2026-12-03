
waypoint_pattern: str = "roygbv"

def get_input(file_path: str) -> str:
    with open(file_path) as f:
        data = f.read()
    return data


def main() -> None:
    input = get_input("src/d2/input.txt")
    distance_traveled: int = 0
    position: int = 0

    for char in input:
        pass  # TODO: Implement
