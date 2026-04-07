class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.head = Node("head")  # dummy head node
        self.size = 0

    def getSize(self):
        return self.size
    
    def isEmpty(self):
        return self.size == 0
    
    def push(self, val):
        temp = Node(val)
        temp.next = self.head.next
        self.head.next = temp
        self.size += 1
    
    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        remove = self.head.next
        self.head.next = self.head.next.next
        self.size -= 1
        return remove.data
    
    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        return self.head.next.data


class Queue:
    def __init__(self):
        self.primary = Stack()
        self.secondary = Stack()
        self.size = 0

    def getSize(self):
        return self.size

    def isEmpty(self):
        return self.size == 0
    
    def enqueue(self, value):
        # Move all elements from primary to secondary
        while not self.primary.isEmpty():
            self.secondary.push(self.primary.pop())

        # Push new element into primary
        self.primary.push(value)

        # Move everything back to primary
        while not self.secondary.isEmpty():
            self.primary.push(self.secondary.pop())

        self.size += 1

    def dequeue(self):
        if self.primary.isEmpty():
            print("Queue is empty")
            return None
        self.size -= 1
        return self.primary.pop()

    def front(self):
        if self.primary.isEmpty():
            print("Queue is empty")
            return None
        return self.primary.peek()


# Test
myQueue = Queue()
myQueue.enqueue(1)
myQueue.enqueue(2)
print(myQueue.front())   # ➝ 1
myQueue.dequeue()
myQueue.enqueue(3)
print(myQueue.front())   # ➝ 2