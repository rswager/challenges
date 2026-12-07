import re
import networkx as nx
from typing import Tuple

## ?<start_point>
## match.groups(start_point)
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

def remove_edges(remove_list_in: list[str], edges_in: list[Tuple[str,str]]) -> list[Tuple[str,str]]:
    new_edges: list[Tuple[str,str]] = []
    for edge in edges_in:
        start,end=edge
        if start not in remove_list_in and end not in remove_list_in:
            new_edges.append(edge)
    return new_edges


if __name__ == "__main__":
    filename = "input_1"
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    inputs: list[str] = content.split("\n")
    edges = parse_edges_from_input(inputs)

    # Part 1
    solved = False
    while not solved:
        G = nx.Graph()
        G.add_edges_from(edges)
        nodes = sorted(list(G.nodes))
        data = nx.adjacency_matrix(G, nodelist=sorted(list(G.nodes))).todense()
        remove_nodes = set()
        for index, each in enumerate(data):
            if sum(each)<4:
                remove_nodes.add(nodes[index])
        if len(G.nodes - remove_nodes) == 1:
            print(G.nodes - remove_nodes)
            solved = True
        else:
            edges = remove_edges(remove_nodes,edges)




