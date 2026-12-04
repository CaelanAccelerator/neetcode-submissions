class Node:
        def __init__(self, val = -1, key = -1, next = None, prev = None):
            self.val = val
            self.key = key
            self.next = next
            self.prev = prev

class LinkedList:
    def __init__(self) -> None:           
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def insertFront(self, node):
        nxt = self.head.next
        node.next = nxt
        nxt.prev = node
        self.head.next = node
        node.prev = self.head

    def remove(self, node):
        pre = node.prev
        nxt = node.next

        pre.next = nxt
        nxt.prev = pre

        node.prev = None
        node.next = None

class LRUCache:   

    def __init__(self, capacity: int):
        self.linkedlist = LinkedList()
        self.kv = defaultdict(Node)
        self.capacity = capacity
        self.size = 0

    def get(self, key: int) -> int:
        if key not in self.kv:
            return -1
        res = self.kv[key]
        self.linkedlist.remove(res)
        self.linkedlist.insertFront(res)
        return res.val

    def put(self, key: int, value: int) -> None:
        if key in self.kv:
            self.kv[key].val = value
            self.linkedlist.remove(self.kv[key])
        else:
            self.kv[key] = Node(value, key)
            self.size += 1
        self.linkedlist.insertFront(self.kv[key])
        if self.capacity < self.size:
            shouldRemove = self.linkedlist.tail.prev
            self.linkedlist.remove(shouldRemove)
            self.size -= 1
            del self.kv[shouldRemove.key]

        
