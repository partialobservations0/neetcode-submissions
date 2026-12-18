class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.lru = []
        self.capacity = capacity

    def get(self, key: int) -> int:

        # update lru
        
        if key in self.cache:
            self.lru.remove(key)
            self.lru.append(key)
            return self.cache[key]
        else:
            return -1
        # return self.cache.get(key,-1)
    


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.lru.remove(key)
            self.lru.append(key)
            self.cache[key] = value
        else:
            if len(self.cache) >= self.capacity:
                x = self.lru.pop(0)
                self.cache.pop(x)

            self.lru.append(key)
            self.cache[key] = value

