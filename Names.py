class Collection:
    def __init__(self):
        self.items = []
        self.current = 0

    def addItem(self, data): 
        self.items.append(data)

    def resetNext(self):
        self.current = 0

    def hasNext(self):
        return self.current < len(self.items)

    def getNext(self):
        if self.hasNext():
            item = self.items[self.current]
            self.current += 1
            return item
        else:
            raise StopIteration("No more items.")

    def isEmpty(self):
        return len(self.items) == 0
    

Names = Collection()
Name = ""

while Name != "quit":
    Name = input("Enter name: ")
    if Name != "quit":  
        if Names.isEmpty():
            Names.addItem(Name)
            print("Name Added")
            print(Names.items)
        else:
            found = False
            for i in range(len(Names.items)):
                if Names.items[i] == Name:
                    found = True
                    Names.items.pop(i)
                    print(f"Name {Name} removed")
                    print(Names.items)
                    break
            if found == False:
                Names.addItem(Name)
                print("Name Added")
                print(Names.items)
    else:
        print("Quit")

Names.resetNext()
while Names.hasNext():
    print(Names.getNext())
