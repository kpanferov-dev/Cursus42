"""

class PrefixDictionary:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node:
                node[c] = {}
            node = node[c]
        node["#"] = True

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if c not in node:
                return False
            node = node[c]
        return "#" in node

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            if c not in node:
                return False
            node = node[c]
        return True
"""

class PrefixDictionary:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            if not c in node:
                node[c] = {}
            node = node[c]
        node["#"] = True


    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if not c in node:
                return False
            node = node[c]
        return "#" in node

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            if not c in node:
                return False
            node = node[c]
        return True

d = PrefixDictionary()
print(d.insert("apple"))
print(d.search("apple"))
print(d.search("app"))