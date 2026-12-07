"""
Day 4: each barcode is a string of colors that is really one short pattern repeated, possibly
with '?' marking unknown characters. Find the length of the shortest repeating pattern.

Approach (split_by_until_size):
    Try pattern sizes 1, 2, 3, ... For a given size, deal the characters into `size` columns
    (like dealing cards). If the pattern really repeats, every column contains only one color
    (ignoring '?'). The first size where that is true is the answer.

Part 1 sums the answer for every line of the file; Part 2 joins the whole file into one barcode.
"""


def parse_input(input_in:str) -> list[str]:
    """Split a string into a list of its individual characters."""
    return list(input_in)

class Combinations:

    def split_by_until_size(self, barcode: list[str]) -> int:
        """Return the smallest pattern size that explains the barcode, or 0 if none does."""
        # (debug print of the barcode we are working on)
        print(barcode)

        # try every possible pattern size from 1 up to the full length of the barcode
        for size in range(1,len(barcode)+1):
            # make `size` empty columns, e.g. size 3 -> [[], [], []].
            # ([[]] * size would reuse ONE list, so a comprehension is used to make separate lists.)
            columns = [[] for _ in range(size)]

            # deal the characters into the columns. index % size cycles 0,1,2,0,1,2,...
            # so with size 3 the characters at positions 0,3,6,... all land in column 0.
            for index, each in enumerate(barcode):
                columns[index%size].append(each)
            # if every column is consistent, this size works; since we try sizes smallest first,
            # the first one that works is the shortest pattern
            if self.validate_columns(columns):
                print(size, columns)
                return size
        return 0

    def validate_columns(self, columns_in) -> bool:
        """Return True if every column holds only one color (a '?' can stand in for any color)."""
        for column in columns_in:
            # set(column) is the distinct characters in this column. One distinct character is fine.
            if len(set(column))!=1:
                # more than one distinct character: remove the '?' wildcards and see what is left.
                # Exactly one real color left is fine (e.g. {'r','?'} -> {'r'});
                # two or more different real colors means the pattern doesn't repeat at this size.
                if len(set(column) - set('?')) != 1:
                    return False
        return True

if __name__ == "__main__":
    # Part 1: every line of the file is its own barcode
    filename = 'my_input_part_1'
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    # split the file into lines, then turn each line into a list of characters
    content = [parse_input(each) for each in content.split("\n")]
    total = 0
    for barcode in content:
        combinations = Combinations()
        # add up the shortest pattern size for each barcode
        total += combinations.split_by_until_size(barcode)

    print(total)

    # Part 2: re-read the same file (it reuses the Part 1 filename), then remove the line breaks
    # so the whole file becomes ONE long barcode and find its shortest pattern size.
    filename = 'my_input_part_1'
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    content = content.replace("\n","")

    combinations = Combinations()
    print(combinations.split_by_until_size(parse_input(content)))
