from collections.abc import Callable

from src.utils.utilities import get_input

WAYPOINTS_DEFAULT: str = "roygbv"


def calc_distance(current_idx: int, start_idx: int, max_distance: int) -> int:

    distance: int = current_idx - start_idx

    if distance <= 0:
        distance += max_distance

    return distance




def calc_total_distance(program: str, waypoints: str=WAYPOINTS_DEFAULT, start_idx: int=0,
                        start_distance: int=0) -> int:

    total_distance: int = 0
    distance: int = start_distance

    wpoint_count: int = len(waypoints)

    for c in program.strip():
        # print(f"prog char: {c}")

        idx_c: int = waypoints.index(c)

        distance = calc_distance(idx_c, start_idx, wpoint_count)

        total_distance += distance

        start_idx = idx_c

    return total_distance


def maximize_distance(program: str) -> str:

    wayp_val_dict: dict[str, int] = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5,
    }

    first_char: str = "r"
    first_char_val: int = wayp_val_dict[first_char]
    # print(f"First char: {first_char}\nFirst char val: {first_char_val}")

    prog_list: list[str] = list(program.strip())

    print(f"Prog list: {prog_list}")
    dist_sort_prog = "".join(sorted(prog_list, key=lambda x: calc_distance(wayp_val_dict[x],
                                                           first_char_val,
                                                           len(wayp_val_dict.items())), reverse=True))

    return dist_sort_prog





def main() -> None:
    prog: list[str] | str = get_input("/home/wjames/github/aoc/src/days/day2/input.txt")

    if not isinstance(prog, str):
        raise TypeError("Program input not of type 'str'")

    # final_distance: int = calc_total_distance(prog)
    # print(f"Total distance: {final_distance}")
    # print(prog)
    test_program: str = prog
    print(f"Got program '{test_program}'")

    print(f"Rearranging the program for max distance...")
    max_dist_prog: str = maximize_distance(test_program)
    print(f"Rearranged '{test_program}' to '{max_dist_prog}'")

    print(f"Calculating final distance...")
    final_distance: int = calc_total_distance(max_dist_prog)
    print(f"Final distance: {final_distance}")


if __name__ == "__main__":
    main()
