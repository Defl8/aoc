from src.utils.utilities import get_input



def main() -> None:
    puzzle_input_str: list[str] = get_input("/home/wjames/github/aoc/src/days/day2/input.txt")
    puzzle_input_int: list[int] = list(map(lambda s: int(s), puzzle_input_str))
    count_dict: dict[int, int] = {i: puzzle_input_int.count(i) for i in
                                   puzzle_input_int}


    top_three: dict[int, int] = dict(sorted(count_dict.items(), key=lambda kv:kv[1], reverse=True)[:3])
    bottom_three: dict[int, int] = dict(sorted(count_dict.items(), key=lambda kv:kv[1])[:3])

    top_three_multiplied, bottom_three_multiplied = 1, 1
    for t, b in zip(top_three.keys(), bottom_three.keys()):
        top_three_multiplied *= t
        bottom_three_multiplied *= b

    print(f"Top three multiplied: {top_three_multiplied}")
    print(f"Bottom three multiplied: {bottom_three_multiplied}")




        


if __name__ == "__main__":
    main()
