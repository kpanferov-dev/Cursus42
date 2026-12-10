# Write a class that implements an LRU (least recebtrly used) cache with O(1) time complexity for both get and put operaions. 
# The cache has a fixed capacity and eevicts the least recentlu used item when full. 
# Your class must declared as follows:
# class LRUCache:
# 
# def __init__(self,capacity:int):
# def get(self, key:int)->int:
# def put(self,key:int,value: int)-> None:
# 
# The class should:
# 
# -Initialize with a positive integer capacity
# -get (key): return the value if exists, -1 otherwise
# -put(key,value):insertor update the key-value pair
# -When capacity is reached, evict the least recently used item before inserting
# -Both gent and put operations count as using the key
# -Implement using a combination of dict and doubly linked list
# 
# cache = LRUCache(2)
# cache.put(1,1) 
# cache.put(2,2)
# print(cache.get(1))       Return 1
# cache.put(3,3)    Evicts key 2
# print(cache.get(2))      Return -1
# cache.put(4,4)    Evicts key 1
# print(cache.get(1))     Return -1

class LRUCache:

    def __init__(self, capacity: int):
        self.list = []
        self.capacity = capacity

    def get(self, key = int) -> int:
        for i in self.list:
            if key in i:
                return i[key]
        return -1

    def put(self, key: int, value: int) -> None:
        item = {}
        item[key] = value
        if len(self.list) == self.capacity:
            self.list.pop()
            self.list.insert(0, item)
        else:
            self.list.append(item)

cache = LRUCache(2)
cache.put(1,1) 
cache.put(2,2)
print(cache.get(1))      
cache.put(3,3)   
print(cache.get(2))     
cache.put(4,4)    
print(cache.get(1))      