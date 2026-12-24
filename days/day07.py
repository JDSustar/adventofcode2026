"""Day 7: Lava Flows - https://adventofcode.com/2026/day/7

Every description is a linear equation between locations, such as
2 * Z - X - Y = 0 for "Z is between X and Y".
"""

from fractions import Fraction


class Equation:
    """sum(coefficient * location) = (x, y), keeping only non-zero coefficients."""

    def __init__(self, terms: dict[str, int], x: int = 0, y: int = 0):
        self.terms = {name: Fraction(value) for name, value in terms.items()}
        self.x, self.y = Fraction(x), Fraction(y)

    def eliminate(self, name: str, other: "Equation") -> None:
        """Remove a location by subtracting a multiple of another equation."""
        factor = self.terms[name] / other.terms[name]
        for key, value in other.terms.items():
            self.terms[key] = self.terms.get(key, 0) - factor * value
            if self.terms[key] == 0:
                del self.terms[key]
        self.x -= factor * other.x
        self.y -= factor * other.y


def parse_line(line: str) -> Equation:
    match line.split():
        case [name, "is", "at", point]:
            x, y = map(int, point.split(","))
            return Equation({name: 1}, x, y)
        case [name, "is", offset, "from", other]:
            x, y = map(int, offset.split(","))
            return Equation({name: 1, other: -1}, x, y)
        case [name, "is", "between", a, "and", b]:
            return Equation({name: 2, a: -1, b: -1})
    raise ValueError(f"cannot read: {line}")


def locate(text: str, target: str) -> str:
    """Solve the equations for one location, by Gaussian elimination."""
    solved_for: dict[str, Equation] = {}
    for line in text.splitlines():
        equation = parse_line(line)
        while usable := equation.terms.keys() & solved_for.keys():
            name = usable.pop()
            equation.eliminate(name, solved_for[name])
        # Never use an equation to remove the target, unless only the target is left.
        others = equation.terms.keys() - {target}
        if others:
            solved_for[others.pop()] = equation
        elif equation.terms:
            scale = equation.terms[target]
            return f"{equation.x / scale},{equation.y / scale}"
    raise ValueError(f"not enough information to find {target}")


def part1(text: str) -> str:
    return locate(text, "SHOVEL")


def part2(text: str) -> str:
    return locate(text, "X")
