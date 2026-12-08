


def bridge_finder(graph):
    result = []

    for u in graph:
        for v in graph[u]:
            if u >= v:
                continue

            seen = {u}
            stack = [u]

            while stack:
                x = stack.pop()

                for y in graph[x]:
                    if {x, y} == {u, v}:
                        continue

                    if y not in seen:
                        seen.add(y)
                        stack.append(y)

            if v not in seen:
                result.append((u, v))

    return sorted(result)