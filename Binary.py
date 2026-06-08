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
Alphabets = {
    "A": 10,
    "B": 11,
    "C": 12,
    "D": 13,
    "E": 14,
    "F": 15
}

Numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
HexValues = ["A1", "C3", "FF", "19", "1F"]

for hex_string in HexValues:
    if len(hex_string) == 2:
        first_char = hex_string[0]
        second_char = hex_string[1]
        value = 0
        
        # Process first character
        if first_char in Alphabets:
            value = Alphabets[first_char] * 16
        elif first_char in Numbers:
            value = int(first_char) * 16
        else:
            print("Invalid character:", first_char)
            continue
            
        # Process second character
        if second_char in Alphabets:
            value += Alphabets[second_char]
        elif second_char in Numbers:
            value += int(second_char)
        else:
            print("Invalid character:", second_char)
            continue
            
        print(value)
    else:
        print("Invalid hex value length:", hex_string)