class Node:
    def __init__(self, data= None,next = None):
        self.data= data
        self.next= next

class Linked_list:
    def __init__(self):
        self.head = None
    
    def insert_at_begining(self, data):
        node = Node(data, self.head)
        self.head = node

    def print(self):
        if self.head==None:
            print("The linked list is empty")
            return
        itr = self.head
        llstr = ''
        while itr:
            llstr = llstr + str(itr.data) + "-->"
            itr = itr.next
        
        print(llstr)
    
    def insert_at_end(self, data):
        if self.head == None :
            self.head = Node(data,None)
            return
        itr = self.head
        while itr.next:
            itr = itr.next
        
        itr.next= Node(data,None)

    def insert_values(self, data_list):
        self.head = None
        for value in data_list:
            self.insert_at_end(value)
        
    def get_length(self):
        count = 0
        itr = self.head
        while itr:
            itr = itr.next
            count+=1
        return count

    def remove_at_given_index(self,index):
        if index<0 or index>=self.get_length():
            raise Exception("Invalid Index")
        count = 0
        itr = self.head
        while itr:
            if count == index-1:
                itr.next= itr.next.next
                break
            itr = itr.next
            count+=1
    def insert_at_index(self,data, index):
        if index < 0 or index >self.get_length():
            raise Exception("Invalid Exception")
    
        if index == 0:
            self.insert_at_begining(data)
            return
        count = 0
        itr = self.head
        while itr:
            if count == index-1:
                itr.next = Node(data,itr.next)
                break
            itr = itr.next
            count +=1

    def reverselist(self):
        pre, cur = None, self.head

        while cur:
            nxt = cur.next
            cur.next = pre
            pre = cur
            cur = nxt

        self.head= pre
        return 
    def remove_duplicates_in_sorted(self):
        
        current = self.head
        while current and current.next:
            if current.data == current.next.data:
                current.next = current.next.next
            else:
                current = current.next
        return
if __name__ == '__main__':
    ll = Linked_list()
    ll.insert_values([1,1,2,2,4,5,6,7,7,8,8,9])
    ll.print()
    ll.remove_duplicates_in_sorted()
    ll.print()
    
