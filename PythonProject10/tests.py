from lists import *
from queue_and_srack import *

#1 Pusta struktura
test_1_1 = SinglyLinkedList()
print(test_1_1.remove_from_beginning())
print(test_1_1.remove_from_end())
print(test_1_1.find(3))
print(test_1_1.remove_value(4))

test_1_2 = DoublyLinkedList()
print(test_1_2.remove_from_beginning())
print(test_1_2.remove_from_end())
print(test_1_2.find(3))
print(test_1_2.remove_value(4))

test_1_3 = CircularSinglyLinkedList()
print(test_1_3.remove_from_beginning())
print(test_1_3.remove_from_end())
print(test_1_3.find(3))
print(test_1_3.remove_value(4))

test_1_4 = CircularDoublyLinkedList()
print(test_1_4.remove_from_beginning())
print(test_1_4.remove_from_end())
print(test_1_4.find(3))
print(test_1_4.remove_value(4))

#2 Jeden węzeł
test_2_1 = SinglyLinkedList()
test_2_1.add_at_beginning(5)
print(test_2_1.remove_from_beginning())
print(test_2_1.remove_from_end())

test_2_2 = DoublyLinkedList()
test_2_2.add_at_beginning(7)
print(test_2_2.remove_from_end())
print(test_2_2.remove_from_beginning())

test_2_3 = CircularSinglyLinkedList()
test_2_3.add_at_beginning(-3)
print(test_2_3.remove_from_beginning())
print(test_2_3.remove_from_end())

test_2_4 = SinglyLinkedList()
test_2_4.add_at_beginning(235)
test_2_4.add_at_end(-25)
print(test_2_4.remove_from_beginning())
print(test_2_4.remove_from_end())

#3 Kilka elementów
test3_1 = SinglyLinkedList()
test3_1.add_at_end(4)
test3_1.add_at_end(9)
test3_1.add_at_end(2)
print(test3_1.to_list())

test3_2 = DoublyLinkedList()
test3_2.add_at_end(4)
test3_2.add_at_end(9)
test3_2.add_at_end(2)
print(test3_2.to_list())

test3_3 = CircularSinglyLinkedList()
test3_3.add_at_end(4)
test3_3.add_at_end(9)
test3_3.add_at_end(2)
print(test3_3.to_list())

test3_4 = CircularDoublyLinkedList()
test3_4.add_at_end(4)
test3_4.add_at_end(9)
test3_4.add_at_end(2)
print(test3_4.to_list())

#4 Duplikaty
test4_1 = SinglyLinkedList()
test4_1.add_at_end(4)
test4_1.add_at_end(9)
test4_1.add_at_end(4)
test4_1.add_at_end(2)
print(test4_1.to_list())
test4_1.remove_value(4)
print(test4_1.to_list())

test4_2 = DoublyLinkedList()
test4_2.add_at_end(4)
test4_2.add_at_end(9)
test4_2.add_at_end(4)
test4_2.add_at_end(2)
print(test4_2.to_list())
test4_2.remove_value(4)
print(test4_2.to_list())

test4_3 = CircularSinglyLinkedList()
test4_3.add_at_end(4)
test4_3.add_at_end(9)
test4_3.add_at_end(4)
test4_3.add_at_end(2)
print(test4_3.to_list())
test4_3.remove_value(4)
print(test4_3.to_list())

test4_4 = CircularDoublyLinkedList()
test4_4.add_at_end(4)
test4_4.add_at_end(9)
test4_4.add_at_end(4)
test4_4.add_at_end(2)
print(test4_4.to_list())
test4_4.remove_value(4)
print(test4_4.to_list())

#5 Cykle
test5_1 = DoublyLinkedList()
test5_1.add_at_end(4)
test5_1.add_at_end(9)
test5_1.add_at_end(2)
print(test5_1.find(99))
print(test5_1.to_list())

test5_2 = CircularDoublyLinkedList()
test5_2.add_at_end(4)
test5_2.add_at_end(9)
test5_2.add_at_end(2)
print(test5_2.find(99))
print(test5_2.to_list())

#6 Kolejka FIFO
test6 = QueueFIFO()
test6.enqueue(4)
test6.enqueue(9)
test6.enqueue(2)
for _ in range(4):
    print(test6.dequeue())

#7 Stos LIFO
test7 = StackLIFO()
test7.push(4)
test7.push(9)
test7.push(2)
for _ in range(4):
    print(test7.pop())