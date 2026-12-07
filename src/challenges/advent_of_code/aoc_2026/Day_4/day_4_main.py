

def parse_input(input_in:str) -> list[str]:
    return list(input_in)

class Combinations:
    valid_colors: list[str]
    whild_card: str

    def __init__(self):
        valid_colors = ['r','o','y','b','g','v']

    def split_by_until_size(self, instruciton: list[str]) -> int:
        print(instruciton)

        for size in range(1,len(instruciton)+1):
            temp = [[] for _ in range(size)]

            for index, each in enumerate(instruciton):
                temp[index%size].append(each)
            if self.validate_row(temp):
                print(size, temp)
                return size
        return 0

    def validate_row(self, table_in) -> bool:
        for list in table_in:
            if len(set(list))!=1:
                if len(set(list) - set('?')) != 1:
                    return False
        return True

if __name__ == "__main__":
    filename = 'my_input_part_1'
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    content = [parse_input(each) for each in content.split("\n")]
    sum = 0
    for barcode in content:
        com = Combinations()
        sum += com.split_by_until_size(barcode)

    print(sum)

    filename = 'my_input_part_1'
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    content = content.replace("\n","")

    con = Combinations()
    print(con.split_by_until_size(parse_input(content)))