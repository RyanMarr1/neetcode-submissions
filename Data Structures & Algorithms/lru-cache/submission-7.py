class Node:
    def __init__(self, key, value, next = None, prev = None):
        self.key = key
        self.value = value
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity

        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        
        self.head.next = self.tail
        self.tail.prev = self.head
        
        self.cache = {}
    
    def reorder(self, key):
        nodeToReorder = self.cache[key]
        nodeToReorder.prev.next = nodeToReorder.next
        nodeToReorder.next.prev = nodeToReorder.prev
        nodeToReorder.prev = self.head
        nodeToReorder.next = self.head.next
        self.head.next.prev = nodeToReorder
        self.head.next = nodeToReorder

    def get(self, key: int) -> int:
        if key in self.cache:
            self.reorder(key)
            return self.cache[key].value
        else:
            return -1


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value = value
            self.reorder(key)
        else:
            if len(self.cache) == self.capacity:
                keyToRemove = self.tail.prev.key
                self.cache.pop(keyToRemove)
                self.tail.prev.prev.next = self.tail
                self.tail.prev = self.tail.prev.prev
            newNode = Node(key, value, self.head.next, self.head)
            self.head.next.prev = newNode
            self.head.next = newNode
            self.cache[key] = newNode


        
