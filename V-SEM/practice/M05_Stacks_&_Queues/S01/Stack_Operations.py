'''
Linear DS
LIFO --> Last in first out

push --> insert
pop -->delete top element
peak --> top element will be visible
is empty --> check stack is empty or not

2 ways to implement stack:
using list
using linked list

key points:
over flow  --> when we try to insert an element into a full stack
under flow --> when we try to delete an element from an empty stack
'''
#using list
class Stack:
    def __init__(self):
        self.items = []
    def push(self,data):
        self.items.append(data)
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return "Stack is empty"
    def peak(self):
        if not self.is_empty():
            return self.items[-1]
        return "Stack is empty"
    def is_empty(self):
        return len(self.items) == 0
s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s.peak())
print(s.pop())
print(s.pop())
print(s.is_empty())

#using Linked List
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class Stack:
    def __init__(self):
        self.top = None
    def push(self,data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
    def pop(self):
        if not self.is_empty():
            val = self.top.data
            self.top = self.top.next
            return val
        return "Stack is empty"
    def peak(self):
        if not self.is_empty():
            return self.top.data
        return "Stack is empty"
    def is_empty(self):
        return self.top is None
    def dispaly(self):
        res = []
        curr = self.top
        while curr:
            res.append(curr.data)
            curr = curr.next
        return curr
s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.dispaly()
print(s.peak())
print(s.pop())
print(s.is_empty())

