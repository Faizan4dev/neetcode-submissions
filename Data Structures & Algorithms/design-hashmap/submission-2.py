class MyHashMap:

    def __init__(self):
        self.map = [[] for i in range (1000)]


    def put(self, key: int, value: int) -> None:
        idx = key % 1000
        for i in range(len(self.map[idx])):
            if key == self.map[idx][i][0]:
                self.map[idx][i][1] = value
                return
        self.map[idx].append([key,value])
            

    def get(self, key: int) -> int:
        idx = key % 1000
        for i in range(len(self.map[idx])):
            if key == self.map[idx][i][0]:
                return self.map[idx][i][1]
        return -1

        

    def remove(self, key: int) -> None:
        idx = key % 1000
        for i in range(len(self.map[idx])):
            if key == self.map[idx][i][0]:
                self.map[idx].pop(i)
                return
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)