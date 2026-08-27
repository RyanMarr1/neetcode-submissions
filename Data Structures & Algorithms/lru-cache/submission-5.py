class Node:
    def __init__(self, key, val, next = None, prev = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

        
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = defaultdict(lambda: None)
        
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            result = self.cache[key].val
            self.update(key)
            return result
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.update(key)
        else:
            newNode = Node(key, value, self.tail, self.tail.prev)
            self.cache[key] = newNode
            self.tail.prev.next = newNode
            self.tail.prev = newNode
            if len(self.cache) > self.capacity:
                del self.cache[self.head.next.key]
                self.head.next = self.head.next.next
                self.head.next.prev = self.head

    def update(self, key):
        targetNode = self.cache[key]
        if targetNode.next == self.tail:
            return
        targetNode.prev.next = targetNode.next
        targetNode.next.prev = targetNode.prev
        targetNode.prev = self.tail.prev
        self.tail.prev.next = targetNode
        targetNode.next = self.tail
        self.tail.prev = targetNode
