# Library Management System - OOP Style

class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def borrow(self):
        """Decrease 1 of book if it have"""

        if self.available_copies > 0:
            self.available_copies -= 1
            return True
        return False
    
    def return_book(self):
        """Increase available copies if not more than total copies"""

        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False
    

class Member:
    BORROW_LIMIT = 3

    def __init__(self, member_id, name, email):
        self.id = member_id
        self.name = name
        self.email = email
        self.borrow = []

    def amount_borrow(self):
        if len(self.borrow) < self.BORROW_LIMIT:
            return True
        return False
    
    def borrow_book(self, book_id):
        if not self.amount_borrow():
            return False
        self.borrow.append(book_id)
        return True
    
    def return_book(self, book_id):
        if book_id in self.borrow:
            self.borrow.remove(book_id)
            return True
        return False
    

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.borrowed = []

    def add_book(self, book_id, title, author, copies):
        """Add a new book to the library"""

        if book_id in self.books:
            print("Book ID already exists.")
            return
        book =  Book(book_id, title, author, copies)
        self.books[book_id] = book
        print(f"Book '{title}' added successfully!")

    def find_book(self, book_id):
        """Find a book by ID"""
        
        return self.books.get(book_id, None)
    
    def add_member(self, member_id, name, email):
        """Register a new library member"""

        if member_id in self.members:
            print("Member ID already exists.")
            return
        member = Member(member_id, name, email)
        self.members[member_id] = member
        print(f"Member '{name}' registered successfully!")

    def find_member(self, member_id):
        """Find a member by ID"""

        return self.members.get(member_id, None)
    
    def borrow_book(self, member_id, book_id):
        """Process a book borrowing transaction"""

        member = self.find_member(member_id)
        book = self.find_book(book_id)

        if not member:
            print("Member not found.")
            return False
        if not book:
            print("Book not found.")
            return False
        if not member.amount_borrow():
            print("Member can't borrow anymore.")
            return False
        if not book.borrow():
            print("No copies available.")
            return False
        
        member.borrow_book(book_id)
        self.borrowed.append({
            'member_id': member_id,
            'book_id': book_id,
            'member_name': member.name,
            'book_title': book.title
        })
        print(f"{member.name} borrowed '{book.title}'")
        return True
    
    def return_book(self, member_id, book_id):
        """Process a book return transaction"""

        member = self.find_member(member_id)
        book = self.find_book(book_id)

        if not member or not book:
            print("Member or book not found.")
            return False
        if not member.return_book(book_id):
            print("Member hasn't borrowed this.")
            return False
        
        book.return_book()
        self.borrowed = [
            i for i in self.borrowed
            if not (i['member_id'] == member_id and i['book_id'] == book_id)
        ]

        print(f"{member.name} returned '{book.title}'")
        return True
    
    def display_available_books(self):
        """Display all books with available copies"""

        print("\n=== Available Books ===")
        for book in self.books.values():
            if book.available_copies > 0:
                print(f"{book.title} by {book.author} - {book.available_copies} copies available")

    def display_member_books(self, member_id):
        """Display books borrowed by a specific member"""
        member = self.find_member(member_id)
        if not member:
            print("Error: Member not found!")
            return
        
        print(f"\n=== Books borrowed by {member.name} ===")
        if not member.borrow:
            print("No books currently borrowed")
        else:
            for book_id in member.borrow:
                book = self.find_book(book_id)
                if book:
                    print(f"- {book.title} by {book.author}")

