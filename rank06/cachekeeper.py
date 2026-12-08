class CacheKeeper:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        value = self.cache.pop(key)
        self.cache[key] = value
        return value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.pop(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.pop(next(iter(self.cache)))


class CacheKeeper:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        value = 
   

    def put(self, key: int, value: int) -> None:


