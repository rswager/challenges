from math import prod

def parse_input(input_in: str) -> list[int]:
    """Take in a string and split it on the new lines"""
    return [int(each) for each in input_in.split("\n")]


def get_usage(parsed_input: list[int]) -> dict[int,int]:
    """Count the usages of each item in our parsed list"""

    return_dict: dict[int,int] = {}.fromkeys(set(parsed_input),0) # get distinct keys and initialize to 0

    # count them
    for each in parsed_input:
        return_dict[each] += 1

    return return_dict


def prod_n_entries(usage_dict: dict[int,int], n_entries: int, reverse: bool) -> int:
    """

    :param usage_dict: usage dict with item ID and the usage
    :param n_entries: the number of entries you wish to add
    :param reverse: true for lowest counts to highest, false counts highest counts to lowest
    :return: the
    """
    if n_entries == 0:
        return 0

    if n_entries > len(usage_dict):
        return 0

    sorted_usage = dict(
        sorted(
                usage_dict.items(),
                key=lambda item: item[1],
                reverse=reverse # want it descending
               )[:n_entries]
    )
    return prod(sorted_usage.keys())




if __name__ == '__main__':
    my_file = 'my_input.txt'
    with open(my_file, "r", encoding="utf-8") as file:
        contents = file.read()

    # Part 1
    parsed = parse_input(contents)
    print(parsed)
    usage = get_usage(parsed)
    print(usage)
    print(prod_n_entries(usage,3,True))

    # Part 2
    print(prod_n_entries(usage, 3, False))
