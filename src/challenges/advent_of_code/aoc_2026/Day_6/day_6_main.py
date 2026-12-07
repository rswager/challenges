"""
Day 6: a square grid of lights is described by an instruction manual of wire connections
("1-2,3" means light 1 connects to lights 2 and 3). Find the light in the exact middle of the grid.

Approach: treat the lights as a graph (lights = nodes, wires = edges).
    - In a grid, the outer ring of lights has fewer than 4 wires and everything inside has exactly 4.
    - Remove all the lights with fewer than 4 connections in one go, which peels off the outer ring.
    - The lights inside lose their outer neighbors, so the next ring now has fewer than 4,
      and we repeat. When one light is left, that is the middle.
"""
import re
import networkx as nx
from typing import Tuple

# Regex for one line like "5-7,6,2":
#   (\d+)            group 1: the start light (one or more digits)
#   -                the literal dash
#   (\d+(?:,\d+)*)   group 2: a number, then zero or more ",number" repeats.
#                    (?:...) is a non-capturing group: it groups the ",number" part so * can repeat
#                    it, without creating an extra group of its own.
INPUT_FORMAT =  r"(\d+)-(\d+(?:,\d+)*)"
def parse_edges_from_input(input_in: list[str]) -> list[Tuple[str,str]]:
    # stored in the following format
    #   Point - (csv of points connected)
    #   1 - 2,3,4
    # should return (1-2), (1-3), (1-4)
    edges = []
    for instruction in input_in:
        # search finds the pattern in the line. It returns None if the line doesn't match
        # (for example a blank line), which is why we check `if match` below.
        match = re.search(INPUT_FORMAT, instruction)
        if match:
            # group(1) is the first set of brackets in the pattern: the start light
            start_point: str = match.group(1)
            # group(2) is the second: "7,6,2". split(",") makes it ["7", "6", "2"]
            end_points:list[str] = match.group(2).split(",")
            # one edge per connection, e.g. 5-7,6,2 gives (5,7), (5,6), (5,2)
            for end_point in end_points:
                edges.append((start_point, end_point))
    return edges

def remove_edges(remove_list_in: list[str], edges_in: list[Tuple[str,str]]) -> list[Tuple[str,str]]:
    """Return the edges that are left once the lights in remove_list_in are taken away.

    A wire can't exist without both of its lights, so any edge touching a removed light is dropped.
    """
    new_edges: list[Tuple[str,str]] = []
    for edge in edges_in:
        # unpack the (start, end) pair into two names
        start,end=edge
        # keep the edge only if NEITHER end is in the removal set
        if start not in remove_list_in and end not in remove_list_in:
            new_edges.append(edge)
    return new_edges


if __name__ == "__main__":
    # read the whole file into one string (relative path: run from this folder)
    filename = "input_1"
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    # one string per line, then turn those lines into (light, light) edges
    inputs: list[str] = content.split("\n")
    edges = parse_edges_from_input(inputs)

    # Part 1
    solved = False
    while not solved:
        # Peel back outer rows until we are left with the solution
        # rebuild the graph from whatever edges are left this pass.
        # networkx makes each light a node from the edges (Graph = undirected, so 1-2 is also 2-1)
        G = nx.Graph()
        G.add_edges_from(edges)
        # sorted node order, so row i of the matrix below is nodes[i]
        # (these are strings, so they sort as text)
        nodes = sorted(G.nodes)
        # adjacency matrix: a table where row i, column j is 1 if node i connects to node j.
        # todense() turns networkx's compact (sparse) form into a normal table.
        adjacency = nx.adjacency_matrix(G, nodelist=nodes).todense()
        # decide who to remove BEFORE removing anyone, so every light is judged against
        # the same snapshot of the graph (this is the "pass" or "peel")
        remove_nodes = set()
        for index, row in enumerate(adjacency):
            # a row's sum is that light's number of connections (its degree).
            # fewer than 4 means it is on the outside of the current grid.
            if sum(row)<4:
                remove_nodes.add(nodes[index])
        # G.nodes - remove_nodes is the lights that would survive this peel.
        # If exactly one would, that is the middle: print it and stop.
        if len(G.nodes - remove_nodes) == 1:
            print(G.nodes - remove_nodes)
            solved = True
        else:
            # otherwise remove the outside lights and their wires, and go round again
            edges = remove_edges(remove_nodes,edges)
