"""
Day 1: count how often each item ID appears in the input, then multiply together
the IDs of the N most-used (Part 1) or N least-used (Part 2) items.

Approach:
    1. parse the file into a list of ints
    2. count the occurrences of each distinct int in a dict (ID -> count)
    3. sort that dict by count, take the first N entries, multiply their IDs
"""
# prod multiplies every item in an iterable together (like sum, but for *)
from math import prod

def parse_input(input_in: str) -> list[int]:
    """Take in a string and split it on the new lines"""
    # split("\n") gives one string per line; int() turns each string into a number
    return [int(each) for each in input_in.split("\n")]


def get_usage(parsed_input: list[int]) -> dict[int,int]:
    """Count the usages of each item in our parsed list"""

    # set() removes duplicates, so we get each distinct ID once.
    # dict.fromkeys(keys, 0) builds a dict with those keys, all starting at a count of 0.
    # ({} is just an empty dict used to call fromkeys on.)
    usage_counts: dict[int,int] = {}.fromkeys(set(parsed_input),0) # get distinct keys and initialize to 0

    # count them
    # walk the full list (duplicates included) and add 1 to that ID's count each time we see it
    for each in parsed_input:
        usage_counts[each] += 1

    return usage_counts


def prod_n_entries(usage_dict: dict[int,int], n_entries: int, reverse: bool) -> int:
    """
    Sort the IDs by how often they are used, take the first n_entries, and multiply their IDs.

    :param usage_dict: usage dict with item ID and the usage
    :param n_entries: the number of entries you wish to multiply together
    :param reverse: True sorts highest counts first, False sorts lowest counts first
    :return: the product of the IDs (the keys, not the counts) of the first n_entries after
             sorting. Returns 0 if n_entries is 0 or is more than the number of distinct IDs.
    """
    # asking for zero entries (or more entries than exist) has no sensible answer, so return 0
    if n_entries == 0:
        return 0

    if n_entries > len(usage_dict):
        return 0

    # usage_dict.items() gives (ID, count) pairs.
    # key=lambda item: item[1] sorts by the count (the 2nd part of each pair).
    # reverse=True puts the biggest counts first; reverse=False puts the smallest first.
    # NOTE: sorted() is stable, so IDs with equal counts stay in the order they were inserted
    #       into the dict (which came from iterating a set in get_usage).
    # [:n_entries] keeps only the first n pairs, and dict(...) turns those pairs back into a dict.
    sorted_usage = dict(
        sorted(
                usage_dict.items(),
                key=lambda item: item[1],
                reverse=reverse # want it descending
               )[:n_entries]
    )
    # multiply together the IDs (keys) that survived the slice
    return prod(sorted_usage.keys())




if __name__ == '__main__':
    # read the whole input file into one string (relative path: run from this folder)
    my_file = 'my_input.txt'
    with open(my_file, "r", encoding="utf-8") as file:
        contents = file.read()

    # Part 1
    parsed = parse_input(contents)
    # (debug prints so you can eyeball the parsed list and the counts)
    print(parsed)
    usage = get_usage(parsed)
    print(usage)
    # reverse=True -> highest counts first, so this multiplies the 3 MOST used IDs
    print(prod_n_entries(usage,3,True))

    # Part 2
    # reverse=False -> lowest counts first, so this multiplies the 3 LEAST used IDs
    print(prod_n_entries(usage, 3, False))
