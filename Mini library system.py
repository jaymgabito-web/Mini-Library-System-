from datetime import datetime

# ---------------------- CLASSES ----------------------
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True  # Default: available


class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email


class Loan:
    def __init__(self, loan_id, book, member):
        self.loan_id = loan_id
        self.book = book
        self.member = member
        self.issue_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.is_active = True  # Default: active loan


# ---------------------- LIBRARY SERVICE ----------------------
class LibraryService:
    def __init__(self):
        # Storage dictionaries
        self.books = {}       # key: book_id, value: Book object
        self.members = {}     # key: member_id, value: Member object
        self.loans = {}       # key: loan_id, value: Loan object
        self.next_loan_id = 1 # Auto-increment loan ID

    # 1. ADD BOOK
    def add_book(self):
        print("\n--- ADD NEW BOOK ---")
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Book Author: ")

        # Create & store book
        new_book = Book(book_id, title, author)
        self.books[book_id] = new_book
        print(f"✅ Book added: {title}")

    # 2. REGISTER MEMBER
    def register_member(self):
        print("\n--- REGISTER MEMBER ---")
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")
        email = input("Enter Member Email: ")

        # Create & store member
        new_member = Member(member_id, name, email)
        self.members[member_id] = new_member
        print(f"✅ Member registered: {name}")

    # 3. BORROW BOOK
    def borrow_book(self):
        print("\n--- BORROW BOOK ---")
        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        # Check if book exists
        if book_id not in self.books:
            print("❌ Error: Book not found!")
            return

        # Check if member exists
        if member_id not in self.members:
            print("❌ Error: Member not found!")
            return

        book = self.books[book_id]
        member = self.members[member_id]

        # Check if available
        if not book.available:
            print("❌ Error: Book is already borrowed!")
            return

        # Process loan
        new_loan = Loan(self.next_loan_id, book, member)
        self.loans[self.next_loan_id] = new_loan
        self.next_loan_id += 1
        book.available = False  # Mark as borrowed

        print(f"✅ Success: {member.name} borrowed '{book.title}'")

    # 5. VIEW BOOKS
    def view_books(self):
        print("\n--- LIBRARY BOOKS ---")
        if not self.books:
            print("📭 No books found.")
            return

        print("📚 Books List:")
        for book in self.books.values():
            status = "✅ Available" if book.available else "❌ Borrowed"
            print(f"ID: {book.book_id} | Title: {book.title} | Author: {book.author} | Status: {status}")

    # 6. VIEW MEMBERS
    def view_members(self):
        print("\n--- LIBRARY MEMBERS ---")
        if not self.members:
            print("📭 No members registered.")
            return

        print("👥 Members List:")
        for member in self.members.values():
            print(f"ID: {member.member_id} | Name: {member.name} | Email: {member.email}")

    # 7. VIEW LOANS
    def view_loans(self):
        print("\n--- ACTIVE LOANS ---")
        if not self.loans:
            print("📭 No loan records found.")
            return

        print("📋 Loans List:")
        for loan in self.loans.values():
            status = "🔵 Active" if loan.is_active else "⚫ Closed"
            print(f"Loan ID: {loan.loan_id} | Book: {loan.book.title} | Borrower: {loan.member.name} | Date: {loan.issue_date} | Status: {status}")


# ---------------------- MAIN PROGRAM ----------------------
def main():
    library = LibraryService()

    while True:
        print("\n===== MINI LIBRARY SYSTEM =====")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("5. View Books")
        print("6. View Members")
        print("7. View Loans")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.register_member()
        elif choice == "3":
            library.borrow_book()
        elif choice == "5":
            library.view_books()
        elif choice == "6":
            library.view_members()
        elif choice == "7":
            library.view_loans()
        elif choice == "8":
            print("🔻 Program closed.")
            break
        else:
            print("⚠️ Invalid choice! Please enter a number between 1-8.")


if __name__ == "__main__":
    main()
