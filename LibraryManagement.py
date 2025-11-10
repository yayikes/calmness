from statistics import mode

class Library:
    def __init__(self):
        self.members = {}   # member_id -> borrow_count
        self.books = {}     # book_title -> borrow_count

    def borrow_book(self, member_id, book_title):
        # Update member borrow count
        self.members[member_id] = self.members.get(member_id, 0) + 1
        # Update book borrow count
        self.books[book_title] = self.books.get(book_title, 0) + 1

    def average_books_borrowed(self):
        if not self.members:
            return 0
        total = sum(self.members.values())
        return total / len(self.members)

    def highest_and_lowest_borrowed_books(self):
        if not self.books:
            return None, None
        highest = max(self.books.items(), key=lambda x: x[1])
        lowest = min(self.books.items(), key=lambda x: x[1])
        return highest, lowest

    def count_zero_borrow_members(self):
        return sum(1 for count in self.members.values() if count == 0)

    def most_frequently_borrowed_book(self):
        if not self.books:
            return None
        # Mode of borrow counts
        borrow_counts = list(self.books.values())
        most_common_count = mode(borrow_counts)
        # Return all books with that count
        return [book for book, count in self.books.items() if count == most_common_count]

    def display(self):
        print("Members:", self.members)
        print("Books:", self.books)


# Example usage
lib = Library()
lib.borrow_book("M1", "BookA")
lib.borrow_book("M2", "BookB")
lib.borrow_book("M1", "BookA")
lib.borrow_book("M3", "BookC")
lib.borrow_book("M2", "BookA")

lib.display()
print("Average books borrowed:", lib.average_books_borrowed())
high, low = lib.highest_and_lowest_borrowed_books()
print("Highest borrowed book:", high)
print("Lowest borrowed book:", low)
print("Zero-borrow members:", lib.count_zero_borrow_members())
print("Most frequently borrowed book(s):", lib.most_frequently_borrowed_book())
