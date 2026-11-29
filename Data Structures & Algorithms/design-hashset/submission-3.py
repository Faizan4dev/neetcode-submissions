class MyHashSet:

    def __init__(self):
        self.buckets = [[] for i in range(100)]
        

    def add(self, key: int) -> None:
        index = key % 100
        if key not in self.buckets[index]:
            self.buckets[index].append(key)
        
        

    def remove(self, key: int) -> None:
        index = key % 100
        if key in self.buckets[index]:
            self.buckets[index].remove(key)

    def contains(self, key: int) -> bool:
        index = key % 100
        if key in self.buckets[index]:
            return True
        else:
            return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)