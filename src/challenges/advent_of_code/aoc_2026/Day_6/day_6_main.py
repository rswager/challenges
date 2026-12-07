import re
import networkx as nx
from typing import Tuple


INPUT_FORMAT =  r"(\d+)-(\d+(?:,\d+)*)"
def parse_edges_from_input(input_in: list[str]) -> list[Tuple[str,str]]:
    # stored in the following format
    #   Point - (csv of points connected)
    #   1 - 2,3,4
    # should return (1-2), (1-3), (1-4)
    edges = []
    for instruction in input_in:
        match = re.search(INPUT_FORMAT, instruction)
        if match:
            start_point: str = match.group(1)
            end_points:list[str] = match.group(2).split(",")
            for end_point in end_points:
                edges.append((start_point, end_point))
    return edges


if __name__ == "__main__":
    filename = "input_1"
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    inputs: list[str] = content.split("\n")
    edges = parse_edges_from_input(inputs)

    G = nx.Graph()
    G.add_edges_from(edges)
    print(nx.adjacency_matrix(G).todense())