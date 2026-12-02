from src.utils.utilities import get_input



def main() -> None:
    puzzle_input_str: list[str] = get_input("/home/wjames/github/aoc/src/days/day1/input.txt")
    puzzle_input_int: list[int] = list(map(lambda s: int(s), puzzle_input_str))
    count_dict: dict[int, int] = {i: puzzle_input_int.count(i) for i in
                                   puzzle_input_int}


    top_three = dict(sorted(count_dict.items(), key=lambda kv:kv[1], reverse=True)[:3])

    output: int = 1
    for k in top_three.keys():
        output *= k

    print(output)
        


if __name__ == "__main__":
    main()
