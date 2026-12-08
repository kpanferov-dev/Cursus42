"""
def task_order(n, prereqs):
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    result = []

    for a, b in prereqs:
        graph[b].append(a)
        indegree[a] += 1

    for _ in range(n):
        for i in range(n):
            if indegree[i] == 0:
                break
        else:
            return []

        result.append(i)
        indegree[i] = -1

        for j in graph[i]:
            indegree[j] -= 1

    return result
"""
def task_order(n: int, prereqs: list[list[int]]) -> list[int]:
    graph = [[] for _ in range(n)]
    indegree =  [0] * n
    result = []

    for a, b in prereqs:
        graph[b].append(a)
        indegree[a] += 1

    for _ in range(n):
        for i in range(n):
            if indegree[i]==0:
                result.append(i)
                indegree[i]=-1
                break
        else:
            return []
        
        for j in graph[i]:
            indegree[j]-=1
        
    return result

            




print(task_order(2, [[1, 0]]))  # Expected: [0, 1]
print(task_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))  # Expected: [0, 1, 2, 3]
print(task_order(2, [[0, 1], [1, 0]]))  # Expected: []
print(task_order(3, []))  # Expected: [0, 1, 2]