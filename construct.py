'''create a class node initialize it with a value.Create a class linked list and perform the following operations:
1)Insert at first
2)Insert at last
3)display the linked list
'''
class Node:
    def __init__(self,data=None):
        self.data=int(input("enter the value"))
        self.next=None

class linkedlist:
    def __init__(self):
        self.head=None
        
    def insert_first(self):
        newnode=Node(None)
        newnode.next=self.head
        self.head=newnode
    
    def insert_last(self):
        newnode=Node(None)   
        if self.head is None:
            self.head=newnode
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=newnode
            
    def display(self):
        if self.head is None:
            print("Empty list")
        else:
            temp=self.head            
            while temp is not None:
                print(temp.data,end=' ')
                temp=temp.next
     
     
ob=linkedlist()
ob.insert_first()   
ob.insert_last()
ob.display()
     
                          
        