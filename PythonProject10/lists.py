class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None



class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
        self.size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self.size += 1

    def remove_from_beginning(self):
        if self.head == None:
            return None
        val = self.head.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        self.head = self.head.next_node
        self.size -= 1
        return val

    def remove_from_end(self):
        if self.head == None:
            return None
        val = self.tail.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        obj = self.head
        tag = 2
        while tag < self.size:
            obj = obj.next_node
            tag += 1
        obj.next_node = None
        self.size -= 1
        self.tail = obj
        return val

    def remove_value(self, value):
        if self.head == None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        obj = self.head
        while obj.next_node != None:
            if obj.next_node.value == value:
                if obj.next_node == self.tail:
                    self.tail = obj
                obj.next_node = obj.next_node.next_node
                self.size -= 1
                return value
            obj = obj.next_node
        return None

    def find(self, value):
        obj = self.head
        while obj != None:
            if obj.value == value:
                return obj
            obj = obj.next_node
        return None

    def to_list(self):
        list = []
        obj = self.head
        while obj != None:
            list.append(obj.value)
            obj = obj.next_node
        return list

    def count_elements(self):
        return self.size



class DoublyLinkedList(SinglyLinkedList):

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.head.previous_node = new_node
            new_node.next_node = self.head
            self.head = new_node
        self.size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            self.tail = new_node
        self.size += 1

    def remove_from_beginning(self):
        if self.head == None:
            return None
        val = self.head.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        self.head = self.head.next_node
        self.head.previous_node = None
        self.size -= 1
        return val

    def remove_from_end(self):
        if self.head == None:
            return None
        val = self.tail.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        self.tail = self.tail.previous_node
        self.tail.next_node = None
        self.size -= 1
        return val

    def remove_value(self, value):
        if self.head == None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        obj = self.head.next_node
        while obj != None:
            if obj.value == value:
                if obj == self.tail:
                    self.tail = obj.previous_node
                    obj.previous_node.next_node = None
                else:
                    obj.previous_node.next_node, obj.next_node.previous_node = obj.next_node, obj.previous_node
                self.size -= 1
                return value
            obj = obj.next_node
        return None

    def to_list_reverse(self):
        list = []
        obj = self.tail
        while obj != None:
            list.append(obj.value)
            obj = obj.previous_node
        return list



class CircularSinglyLinkedList(SinglyLinkedList):

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
            self.tail.next_node = new_node
        self.size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
            self.tail.next_node = self.head
        self.size += 1

    def remove_from_beginning(self):
        if self.head == None:
            return None
        val = self.head.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        self.head = self.head.next_node
        self.tail.next_node = self.head
        self.size -= 1
        return val

    def remove_from_end(self):
        if self.head == None:
            return None
        val = self.tail.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        obj = self.head
        tag = 2
        while tag < self.size:
            obj = obj.next_node
            tag += 1
        obj.next_node = None
        self.size -= 1
        self.tail = obj
        self.tail.next_node = self.head
        return val

    def remove_value(self, value):
        if self.head == None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        obj = self.head
        idx = 0
        while idx < self.size:
            if obj.next_node.value == value:
                if obj.next_node == self.tail:
                    self.tail = obj
                obj.next_node = obj.next_node.next_node
                self.size -= 1
                return value
            obj = obj.next_node
            idx += 1
        return None

    def find(self, value):
        obj = self.head
        idx = 0
        while idx < self.size:
            if obj.value == value:
                return obj
            obj = obj.next_node
            idx += 1
        return None

    def to_list(self):
        list = []
        obj = self.head
        idx = 0
        while idx < self.size:
            list.append(obj.value)
            obj = obj.next_node
            idx += 1
        return list



class CircularDoublyLinkedList(DoublyLinkedList):

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            self.head.previous_node = new_node
            new_node.next_node = self.head
            self.head = new_node
            new_node.previous_node = self.tail
            self.tail.next_node = new_node
        self.size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            self.tail = new_node
            new_node.next_node = self.head
            self.head.previous_node = new_node
        self.size += 1

    def remove_from_beginning(self):
        if self.head == None:
            return None
        val = self.head.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        self.head = self.head.next_node
        self.head.previous_node = self.tail
        self.tail.next_node = self.head
        self.size -= 1
        return val

    def remove_from_end(self):
        if self.head == None:
            return None
        val = self.tail.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return val
        self.tail = self.tail.previous_node
        self.tail.next_node = self.head
        self.head.previous_node = self.tail
        self.size -= 1
        return val

    def remove_value(self, value):
        if self.head == None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        obj = self.head.next_node
        idx = 1
        while idx < self.size:
            if obj.value == value:
                if obj == self.tail:
                    self.tail = obj.previous_node
                obj.previous_node.next_node, obj.next_node.previous_node = obj.next_node, obj.previous_node
                self.size -= 1
                return value
            obj = obj.next_node
            idx += 1
        return None

    def find(self, value):
        obj = self.head
        idx = 0
        while idx < self.size:
            if obj.value == value:
                return obj
            obj = obj.next_node
            idx += 1
        return None

    def to_list(self):
        list = []
        obj = self.head
        idx = 0
        while idx < self.size:
            list.append(obj.value)
            obj = obj.next_node
            idx += 1
        return list

    def to_list_reverse(self):
        list = []
        obj = self.tail
        idx = 0
        while idx < self.size:
            list.append(obj.value)
            obj = obj.previous_node
            idx += 1
        return list