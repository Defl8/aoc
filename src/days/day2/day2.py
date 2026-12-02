from src.utils.utilities import get_input


def main() -> None:
    prog: list[str] | str = get_input("/home/wjames/github/aoc/src/days/day2/input.txt")

    if not isinstance(prog, str):
        raise TypeError("Program input not of type 'str'")

    wayps: str = "roygbv"
    # prog: str = "roygbv"

    start: int = 0
    total_distance: int = 0
    for c in prog.strip():
        print(f"prog char: {c}")
        idx_c: int = wayps.index(c)
        distance: int = idx_c - start
        distance += len(wayps) if distance <= 0 else 0
        total_distance += distance

        start = idx_c

    print(f"Total distance: {total_distance}")


if __name__ == "__main__":
    main()
