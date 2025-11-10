class Node:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.next = None


class StudentList:
    def __init__(self):
        self.head = None

    # Add new student to end
    def add(self, roll, name, marks):
        new_node = Node(roll, name, marks)

        if not self.head:
            self.head = new_node
            print("Student added.")
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        print("Student added.")

    # Delete using roll number
    def delete(self, roll):
        temp = self.head
        prev = None

        while temp:
            if temp.roll == roll:
                if prev:
                    prev.next = temp.next
                else:
                    self.head = temp.next
                print("Record deleted.")
                return
            prev = temp
            temp = temp.next

        print("Record not found.")

    # Update
    def update(self, roll, new_name=None, new_marks=None):
        temp = self.head
        while temp:
            if temp.roll == roll:
                if new_name:
                    temp.name = new_name
                if new_marks is not None:
                    temp.marks = new_marks
                print("Record updated.")
                return
            temp = temp.next
        print("Record not found.")

    # Search
    def search(self, roll):
        temp = self.head
        while temp:
            if temp.roll == roll:
                print(f"Found: Roll={temp.roll}, Name={temp.name}, Marks={temp.marks}")
                return
            temp = temp.next
        print("Record not found.")

    # Display
    def display(self):
        temp = self.head
        if not temp:
            print("No records.")
            return

        print("\n--- Student Records ---")
        while temp:
            print(f"Roll: {temp.roll}, Name: {temp.name}, Marks: {temp.marks}")
            temp = temp.next
        print("------------------------")

    # Sort using lambda
    def sort(self, key="marks", reverse=False):
        if not self.head:
            print("No records to sort.")
            return

        # Step 1: Convert LL to list
        arr = []
        temp = self.head
        while temp:
            arr.append(temp)
            temp = temp.next

        # Step 2: Sorting using lambda
        sort_key = lambda node: node.marks if key == "marks" else node.roll
        arr.sort(key=sort_key, reverse=reverse)

        # Step 3: Rebuild LL
        self.head = arr[0]
        temp = self.head
        for node in arr[1:]:
            temp.next = node
            temp = temp.next
        temp.next = None

        print("Records sorted.")


# ---------------------------
#           MAIN
# ---------------------------
def main():
    sl = StudentList()

    while True:
        print("""
1. Add Student
2. Delete Student
3. Update Student
4. Search Student
5. Display All
6. Sort Records
7. Exit
""")

        choice = int(input("Enter choice: "))

        if choice == 1:
            roll = int(input("Roll: "))
            name = input("Name: ")
            marks = float(input("Marks: "))
            sl.add(roll, name, marks)

        elif choice == 2:
            roll = int(input("Enter roll to delete: "))
            sl.delete(roll)

        elif choice == 3:
            roll = int(input("Enter roll to update: "))
            name = input("New name (blank to skip): ")
            marks_in = input("New marks (blank to skip): ")
            marks = float(marks_in) if marks_in else None
            sl.update(roll, name if name else None, marks)

        elif choice == 4:
            roll = int(input("Enter roll to search: "))
            sl.search(roll)

        elif choice == 5:
            sl.display()

        elif choice == 6:
            print("Sort by:\n1. Marks\n2. Roll Number")
            key_option = int(input("Enter: "))
            key = "marks" if key_option == 1 else "roll"

            print("Order:\n1. Ascending\n2. Descending")
            order_option = int(input("Enter: "))
            reverse = (order_option == 2)

            sl.sort(key=key, reverse=reverse)

        elif choice == 7:
            print("Exiting...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
