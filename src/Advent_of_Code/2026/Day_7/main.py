
import re
from fractions import Fraction

def parse_instructions(lines):
    constraints = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # X is at 123,456
        match = re.fullmatch(
            r"([A-Z]+) is at (-?\d+),(-?\d+)", line
        )

        if match:
            name, x, y = match.groups()

            constraints.append({
                "locations": {name: 1},
                "offset": (int(x), int(y))
            })
            continue

        # Y is +17,-161 from X
        match = re.fullmatch(
            r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)",
            line
        )

        if match:
            target, dx, dy, source = match.groups()

            constraints.append({
                "locations": {target: 1, source: -1},
                "offset": (int(dx), int(dy))
            })
            continue

        # Z is between X and Y
        match = re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)",
            line
        )

        if match:
            target, first, second = match.groups()

            constraints.append({
                "locations": {
                    target: 2,
                    first: -1,
                    second: -1
                },
                "offset": (0, 0)
            })
            continue

        raise ValueError(f"Unrecognized instruction: {line}")

    return constraints


def solve_constraints(constraints):
    locations = {}

    changed = True

    while changed:
        changed = False

        for constraint in constraints:
            remaining = {}
            offset_x, offset_y = map(Fraction, constraint["offset"])

            # Substitute all known locations.
            for name, coefficient in constraint["locations"].items():
                if name in locations:
                    x, y = locations[name]

                    offset_x -= coefficient * x
                    offset_y -= coefficient * y
                else:
                    remaining[name] = coefficient

            # No unknown locations: check consistency.
            if not remaining:
                if offset_x != 0 or offset_y != 0:
                    raise ValueError(
                        f"Inconsistent constraint: {constraint}"
                    )
                continue

            # More than one unknown: cannot solve yet.
            if len(remaining) > 1:
                continue

            # Exactly one unknown: isolate it.
            name, coefficient = next(iter(remaining.items()))

            if coefficient == 0:
                raise ValueError("Zero coefficient for unknown location")

            coordinates = (
                offset_x / coefficient,
                offset_y / coefficient
            )

            # Check against any previously established value.
            if name in locations:
                if locations[name] != coordinates:
                    raise ValueError(
                        f"Conflicting coordinates for {name}"
                    )
            else:
                locations[name] = coordinates
                changed = True

    return locations

constraints = None

with open("input.txt", "r") as file:
    constraints = parse_instructions(file.readlines())

locations = solve_constraints(constraints)

print(locations["SHOVEL"])
print(locations)
print(locations["X"])