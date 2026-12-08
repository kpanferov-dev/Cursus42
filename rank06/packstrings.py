def pack(strs):
    return "".join(str(len(s)) + "#" + s for s in strs)


def unpack(s):
    res = []
    i = 0

    while i < len(s):
        j = s.index("#", i)
        n = int(s[i:j])
        i = j + 1
        res.append(s[i:i+n])
        i += n

    return res

def pack(strs: list[str]) -> str:
    return "".join(str(len(s))+"#"+ s for s in strs)
def unpack(s: str) -> list[str]:
    res = []
    i = 0
    while i < len(s):
        j = s.index("#",i)
        n = int(s[i:j])
        i = j + 1
        res.append(s[i:i+n])
        i += n
    return res

print(unpack(pack(["hello", "world"])))  # Expected: ["hello", "world"]
print(unpack(pack([])))  # Expected: []
print(unpack(pack([""])))  # Expected: [""]
print(unpack(pack(["42", "exam#net", "level:6"])))  # Expected: ["42", "exam#net", "level:6"]