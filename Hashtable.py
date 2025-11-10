class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.DELETED = "<DELETED>"

    def hash_function(self, key):
        return key % self.size

    def insert(self, key):
        index = self.hash_function(key)
        start_index = index

        while self.table[index] is not None and self.table[index] != self.DELETED:
            if self.table[index] == key:
                print("Key already exists!")
                return
            index = (index + 1) % self.size
            if index == start_index:
                print("Hash table is full!")
                return

        self.table[index] = key
        print(f"Inserted {key}")
    
    def search(self, key):
        index = self.hash_function(key)
        start_index = index

        while self.table[index] is not None:
            if self.table[index] == key:
                print(f"Key {key} found at index {index}")
                return index
            index = (index + 1) % self.size
            if index == start_index:
                break

        print(f"Key {key} not found")
        return None

    def delete(self, key):
        index = self.search(key)
        if index is not None:
            self.table[index] = self.DELETED
            print(f"Key {key} deleted")

    def display(self):
        print("\nHash Table:")
        for i, val in enumerate(self.table):
            print(f"Index {i}: {val}")
        print()


# ----------- MENU-DRIVEN PROGRAM ------------
if __name__ == "__main__":
    size = int(input("Enter hash table size: "))
    ht = HashTable(size)

    while True:
        print("\nOperations:")
        print("1. Insert")
        print("2. Search")
        print("3. Delete")
        print("4. Display")
        print("5. Exit")
        
        choice = int(input("Enter choice: "))

        if choice == 1:
            key = int(input("Enter key to insert: "))
            ht.insert(key)

        elif choice == 2:
            key = int(input("Enter key to search: "))
            ht.search(key)

        elif choice == 3:
            key = int(input("Enter key to delete: "))
            ht.delete(key)

        elif choice == 4:
            ht.display()

        elif choice == 5:
            print("Exiting...")
            break
        
        else:
            print("Invalid choice!")
