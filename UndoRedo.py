class TextEditor:
    def __init__(self):
        self.document = ""
        self.undo_stack = []
        self.redo_stack = []

    def make_change(self, new_text):
        self.undo_stack.append(self.document)
        self.document = new_text
        self.redo_stack.clear()
        print("Change applied.")

    def undo(self):
        if not self.undo_stack:
            print("Nothing to undo.")
            return
        self.redo_stack.append(self.document)
        self.document = self.undo_stack.pop()
        print("Undo performed.")

    def redo(self):
        if not self.redo_stack:
            print("Nothing to redo.")
            return
        self.undo_stack.append(self.document)
        self.document = self.redo_stack.pop()
        print("Redo performed.")

    def display(self):
        print(f"Current Document State: \"{self.document}\"")


def main():
    editor = TextEditor()
    while True:
        print("\n1. Make a Change\n2. Undo\n3. Redo\n4. Display Document\n5. Exit")
        choice = int(input("Enter choice: "))
        if choice == 1:
            new_text = input("Enter new document text: ")
            editor.make_change(new_text)
        elif choice == 2:
            editor.undo()
        elif choice == 3:
            editor.redo()
        elif choice == 4:
            editor.display()
        elif choice == 5:
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
