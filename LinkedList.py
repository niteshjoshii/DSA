class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
    def append(self,data):       #insert at last
        new_node=Node(data)
        if self.head == None:
            self.head=new_node
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=new_node
    def insert_at_position(self,data,position):
        new_node=Node(data)
        c=1
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while(c!=position-1):
                temp=temp.next
                c+=1
            new_node.next=temp.next
            temp.next=new_node
    def delete_from_position(self,position):
        c=1
        if position==1:
            self.head=self.head.next
            return
        temp=self.head
        while(c!=position-1):
            temp=temp.next
            c+=1
        temp.next=temp.next.next

    def display(self):
        temp=self.head
        while(temp):
            print(temp.data,end="->")
            temp=temp.next
        print("None")
    def pop(self):
        if self.head == None:
            return
        if self.head.next==None:
            self.head=None
            return
        else:
            temp=self.head
            while(temp.next.next):
                temp=temp.next
            temp.next=None
    def reverse_LinkedList(self):
        previous = None
        current = self.head
        while current:
            nxt=current.next
            current.next=previous
            previous=current
            current=nxt
        self.head=previous
    def count_nodes(self):
        c=1
        temp=self.head
        while(temp.next!=None):
            temp=temp.next
            c+=1
        print(c)
    def find_middle_of_LinkedList_not_optimized(self):
        c=1
        temp=self.head
        while(temp.next!= None):
            temp=temp.next
            c+=1
        c1=(c//2)+1
        x=1
        temp=self.head
        while(x!=c1):
            temp=temp.next
            x+=1
        print(temp.data)
    def find_middle_optimized(self):
        fast=self.head
        slow=self.head
        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
        print(slow.data)
    def find_cycle(self):
        fast=self.head
        slow=self.head
        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
            if fast==slow:
                print("cycle found")
                return
            
        print("not found")
    def check_pallendrome(self):
        # finding half
        slow=self.head
        fast=self.head
        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
        #we found slow
        #reversing the second half
        prev=None
        curr=slow
        while curr:
            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node
        #we got the reverse of second half
        first=self.head
        second=prev
        while second:
            if first.data!=second.data:
                print("Not Pallendrome")
                return
            first=first.next
            second=second.next
        print("Pallendrome")
    def remove_nth_node_from_end(self,n):
        length=0
        temp=self.head
        while(temp):
            temp=temp.next
            length+=1
        c=1
        temp1=self.head
        while(c!=length-n):
            temp1=temp1.next
            c+=1
        temp1.next=temp1.next.next
            
        

l1=LinkedList()
l1.append(1)
l1.append(2)
l1.append(2)
l1.append(1)
l1.append(4)
l1.count_nodes()
l1.display()
