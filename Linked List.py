class Node:
  def __init__(self,data):
    self.data = data
    self.Next = None

n1=Node('istanbul')
n2=Node('Ankara')
n3=Node('İzmir')
n4=Node('Kayseri')
n5=Node('Adana')

print(n1.data)

print(n2.data)

print(n3.data)
print(n4.data)
print(n5.data)


n1.next=n2
n2.next=n3
n3.next=n4
n4.next=n5

temp=n1
while temp!=None:
  print(temp.data+'__')
  temp=temp.next#for next value

class linkedlist:
  def __init__(self):
    self.head=None
    self.tail=None


  def __add__front(self, new):
    if self.head==None:
      self.head=new
      self.tail=new
    else:
      new.next=self.head
      self.head=new
  def __add__tail(self, new):

    if self.tail == None:

      self.head = new

      self.tail = new

    else:
      self.tail.next=new
      self.tail=new
  def __add__between(self,other):
    pass
  def  travers(self,other):
    tem=self.head
    while temp!=None:
      print(temp.data)
      temp=temp.next

c1=Node('Turkey')
c2=Node('Azer')
ll=linkedlist()
ll.add__front(c1)
ll.add__tail(c2)
ll.travers()











