class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                return
        self.table[index].append([key, value])

    def search(self, key):
        index = self.hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        index = self.hash_function(key)
        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                return True
        return False

    def display(self):
        for i in range(self.size):
            print(f"Index {i}: {self.table[i]}")

def main():
    ht = HashTable()

    while True:
        print("\n1. Insert\n2. Search\n3. Delete\n4. Display\n5. Exit")
        choice = int(input("Enter choice: "))

        if choice == 1:
            key = int(input("Enter key: "))
            value = input("Enter value: ")
            ht.insert(key, value)
        elif choice == 2:
            key = int(input("Enter key to search: "))
            result = ht.search(key)
            if result is not None:
                print(f"Value found: {result}")
            else:
                print("Key not found")
        elif choice == 3:
            key = int(input("Enter key to delete: "))
            if ht.delete(key):
                print("Key deleted")
            else:
                print("Key not found")
        elif choice == 4:
            ht.display()
        elif choice == 5:
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
