class Node:
    def __init__(self, key = -1, val = -1, next = None, prev = None) -> None:
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev
        self.usedTime = 1

class LinkedList :
    def __init__(self) -> None:
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
    def insertHead(self, node):
        nxt = self.head.next
        self.head.next = node
        node.prev = self.head
        nxt.prev = node
        node.next = nxt
    def remove(self, node):
        print(node.key, node.val)
        pre = node.prev
        nxt = node.next
        pre.next = nxt
        nxt.prev = pre
        node.prev = None
        node.next = None
    def popTail(self):
        if not self.empty():
            popped = self.tail.prev
            pre = popped.prev
            pre.next = self.tail
            self.tail.prev = pre
            popped.prev = None
            popped.next = None
            return popped

    def empty(self):
        return self.head.next == self.tail

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.leastUsedTime = 0
        self.timeBucket = defaultdict(LinkedList)
        self.kv = defaultdict(Node)

    def get(self, key: int) -> int:
        if key not in self.kv:
            return -1
        resNode = self.kv[key]
        self.timeBucket[resNode.usedTime].remove(resNode)
        if self.leastUsedTime == resNode.usedTime and self.timeBucket[resNode.usedTime].empty():
            self.leastUsedTime += 1
        resNode.usedTime += 1
        self.timeBucket[resNode.usedTime].insertHead(resNode)
        return resNode.val

    def put(self, key: int, value: int) -> None:
        if key in self.kv:
            useNode = self.kv[key]
            useNode.val = value
            self.timeBucket[useNode.usedTime].remove(useNode)
            if self.leastUsedTime == useNode.usedTime and self.timeBucket[useNode.usedTime].empty():
                self.leastUsedTime += 1
            useNode.usedTime += 1
            self.timeBucket[useNode.usedTime].insertHead(useNode)
            return
        newNode = Node(key, value)
        self.kv[key] = newNode
        self.timeBucket[newNode.usedTime].insertHead(newNode)
        self.size += 1
        if self.size > self.capacity:
            del self.kv[self.timeBucket[self.leastUsedTime].popTail().key]
            self.size -= 1
        self.leastUsedTime = 1

            
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)