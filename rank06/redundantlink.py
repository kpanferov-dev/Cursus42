"""
def redundant_link(edges: list[list[int]]) -> list[int]:
    parent = list(range(len(edges) + 1))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for u, v in edges:
        a = find(u)
        b = find(v)

        if a == b:
            return [u, v]

        parent[a] = b

    return []

"""

def redundant_link(edges: list[list[int]]) -> list[int]:
    parent = list(range(len(edges)+1))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for u, v in edges:
        a = find(u)
        b = find(v)
        if a ==b:
            return[u,v]
        parent[a] = b

    return[]
        
print(redundant_link([[1, 2], [1, 3], [2, 3]]))  # Expected: [2, 3]
print(redundant_link([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]))  # Expected: [1, 4]
print(redundant_link([[1, 4], [3, 4], [1, 3], [1, 2], [4, 5]]))  # Expected: [1, 3]


