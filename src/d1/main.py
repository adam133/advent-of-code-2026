from dataclasses import dataclass


@dataclass
class Entry:
    value: int
    occurrences: int

def add_entry_to_entries(entries: list[Entry], value: int) -> list[Entry]:
    for entry in entries:
        if entry.value == value:
            entry.occurrences += 1
            return entries
    entries.append(Entry(value=value, occurrences=1))
    return entries

def multiply_top_entries(entries: list[Entry], top_n: int) -> int:
    result = 1
    for entry in entries[:top_n]:
        result *= entry.value
    return result


def main() -> None:
    with open("src/d1/input.txt") as f:
        data = f.read()

    entries: list[Entry] = []
    for line in data.splitlines():
        int_value: int = int(line)
        entries = add_entry_to_entries(entries, int_value)

    # sort entries by occurrences in ascending order for least common
    entries.sort(key=lambda e: e.occurrences, reverse=False)

    # multiply the first 3 entries by occurrences
    result = multiply_top_entries(entries, top_n=3)
    print(result)
