from lists import SinglyLinkedList

class QueueFIFO:
    def __init__(self):
        self.queue = SinglyLinkedList()

    def enqueue(self, value):
        self.queue.add_at_end(value)

    def dequeue(self):
        return self.queue.remove_from_beginning()

    def peek(self):
        if self.queue.head == None:
            return None
        return self.queue.head.value

class StackLIFO:
    def __init__(self):
        self.stack = SinglyLinkedList()

    def push(self, value):
        self.stack.add_at_beginning(value)

    def pop(self):
        return self.stack.remove_from_beginning()