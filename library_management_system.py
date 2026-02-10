"""
City Library Management System
A comprehensive system to manage books, members, and library operations.
"""

from datetime import datetime
from typing import Dict, List, Optional

class LibraryManagementSystem:
    def __init__(self):
        # Data storage
        self.books = {}  # book_id: book_info
        self.members = {}  # member_id: member_info
        self.borrow_log = []  # List of borrow/return transactions
        
        # Auto-increment IDs
        self.next_book_id = 1
        self.next_member_id = 1
        
        print("City Library Management System Initialized!")
        print("=" * 50)
    
    # ==================== BOOK MANAGEMENT ====================
    
    def add_book(self, title: str, author: str, genre: str) -> int:
        """Add a new book to the library"""
        book_id = self.next_book_id
        self.books[book_id] = {
            'book_id': book_id,
            'title': title,
            'author': author,
            'genre': genre,
            'availability': 'Available',
            'borrowed_by': None,
            'date_added': datetime.now().strftime("%Y-%m-%d")
        }
        self.next_book_id += 1
        print(f"Book added successfully! Book ID: {book_id}")
        return book_id
    
    def display_all_books(self):
        """Display all books in the library"""
        if not self.books:
            print("No books in the library yet.")
            return
        
        print("\nALL BOOKS IN LIBRARY:")
        print("-" * 80)
        print(f"{'ID':<4} {'Title':<25} {'Author':<20} {'Genre':<15} {'Status':<12}")
        print("-" * 80)
        
        for book in self.books.values():
            status = f"{book['availability']}"
            if book['borrowed_by']:
                status += f" (Member {book['borrowed_by']})"
            
            print(f"{book['book_id']:<4} {book['title'][:24]:<25} "
                  f"{book['author'][:19]:<20} {book['genre'][:14]:<15} {status:<12}")
    
    # ==================== MEMBER MANAGEMENT ====================
    
    def register_member(self, name: str, age: int, contact: str) -> int:
        """Register a new library member"""
        member_id = self.next_member_id
        self.members[member_id] = {
            'member_id': member_id,
            'name': name,
            'age': age,
            'contact': contact,
            'borrowed_books': [],
            'registration_date': datetime.now().strftime("%Y-%m-%d")
        }
        self.next_member_id += 1
        print(f"Member registered successfully! Member ID: {member_id}")
        return member_id
    
    def display_all_members(self):
        """Display all registered members"""
        if not self.members:
            print("No members registered yet.")
            return
        
        print("\nALL REGISTERED MEMBERS:")
        print("-" * 70)
        print(f"{'ID':<4} {'Name':<20} {'Age':<5} {'Contact':<15} {'Books Borrowed':<15}")
        print("-" * 70)
        
        for member in self.members.values():
            books_count = len(member['borrowed_books'])
            print(f"{member['member_id']:<4} {member['name'][:19]:<20} "
                  f"{member['age']:<5} {member['contact'][:14]:<15} {books_count:<15}")
    
    # ==================== BORROW & RETURN SYSTEM ====================
    
    def borrow_book(self, member_id: int, book_id: int) -> bool:
        """Process book borrowing"""
        # Validate member exists
        if member_id not in self.members:
            print(f"Error: Member ID {member_id} not found!")
            return False
        
        # Validate book exists
        if book_id not in self.books:
            print(f"Error: Book ID {book_id} not found!")
            return False
        
        # Check if book is available
        if self.books[book_id]['availability'] != 'Available':
            print(f"Error: Book '{self.books[book_id]['title']}' is already issued!")
            return False
        
        # Process borrowing
        self.books[book_id]['availability'] = 'Issued'
        self.books[book_id]['borrowed_by'] = member_id
        self.members[member_id]['borrowed_books'].append(book_id)
        
        # Log the transaction
        transaction = {
            'type': 'BORROW',
            'member_id': member_id,
            'member_name': self.members[member_id]['name'],
            'book_id': book_id,
            'book_title': self.books[book_id]['title'],
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.borrow_log.append(transaction)
        
        print(f"Success: Book '{self.books[book_id]['title']}' borrowed by {self.members[member_id]['name']}")
        return True
    
    def return_book(self, member_id: int, book_id: int) -> bool:
        """Process book return"""
        # Validate member exists
        if member_id not in self.members:
            print(f"Error: Member ID {member_id} not found!")
            return False
        
        # Validate book exists
        if book_id not in self.books:
            print(f"Error: Book ID {book_id} not found!")
            return False
        
        # Check if book is actually borrowed by this member
        if book_id not in self.members[member_id]['borrowed_books']:
            print(f"Error: Book '{self.books[book_id]['title']}' was not borrowed by this member!")
            return False
        
        # Process return
        self.books[book_id]['availability'] = 'Available'
        self.books[book_id]['borrowed_by'] = None
        self.members[member_id]['borrowed_books'].remove(book_id)
        
        # Log the transaction
        transaction = {
            'type': 'RETURN',
            'member_id': member_id,
            'member_name': self.members[member_id]['name'],
            'book_id': book_id,
            'book_title': self.books[book_id]['title'],
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.borrow_log.append(transaction)
        
        print(f"Success: Book '{self.books[book_id]['title']}' returned by {self.members[member_id]['name']}")
        return True
    
    # ==================== SEARCH & REPORTS ====================
    
    def search_books_by_title(self, title: str) -> List[Dict]:
        """Search books by title (partial match)"""
        results = []
        title_lower = title.lower()
        
        for book in self.books.values():
            if title_lower in book['title'].lower():
                results.append(book)
        
        if results:
            print(f"\nFound {len(results)} book(s) matching '{title}':")
            print("-" * 60)
            for book in results:
                status = book['availability']
                if book['borrowed_by']:
                    status += f" (Member {book['borrowed_by']})"
                print(f"ID: {book['book_id']} | {book['title']} by {book['author']} | {status}")
        else:
            print(f"No books found matching '{title}'")
        
        return results
    
    def search_books_by_author(self, author: str) -> List[Dict]:
        """Search books by author (partial match)"""
        results = []
        author_lower = author.lower()
        
        for book in self.books.values():
            if author_lower in book['author'].lower():
                results.append(book)
        
        if results:
            print(f"\nFound {len(results)} book(s) by '{author}':")
            print("-" * 60)
            for book in results:
                status = book['availability']
                if book['borrowed_by']:
                    status += f" (Member {book['borrowed_by']})"
                print(f"ID: {book['book_id']} | {book['title']} | {status}")
        else:
            print(f"No books found by '{author}'")
        
        return results
    
    def show_available_books_by_genre(self, genre: str) -> List[Dict]:
        """Show all available books in a specific genre"""
        results = []
        genre_lower = genre.lower()
        
        for book in self.books.values():
            if (genre_lower in book['genre'].lower() and 
                book['availability'] == 'Available'):
                results.append(book)
        
        if results:
            print(f"\nAvailable books in '{genre}' genre:")
            print("-" * 60)
            for book in results:
                print(f"ID: {book['book_id']} | {book['title']} by {book['author']}")
        else:
            print(f"No available books found in '{genre}' genre")
        
        return results
    
    def list_members_with_borrowed_books(self):
        """List all members who currently have borrowed books"""
        members_with_books = []
        
        for member in self.members.values():
            if member['borrowed_books']:
                members_with_books.append(member)
        
        if members_with_books:
            print(f"\nMembers with borrowed books ({len(members_with_books)}):")
            print("-" * 70)
            for member in members_with_books:
                book_titles = []
                for book_id in member['borrowed_books']:
                    book_titles.append(self.books[book_id]['title'])
                
                print(f"Member {member['member_id']}: {member['name']}")
                print(f"   Books: {', '.join(book_titles)}")
                print()
        else:
            print("No members currently have borrowed books")
        
        return members_with_books
    
    def get_most_popular_genre(self) -> Optional[str]:
        """Find the most popular genre based on issued books"""
        if not self.borrow_log:
            print("No borrowing history available")
            return None
        
        genre_count = {}
        
        # Count borrows by genre
        for transaction in self.borrow_log:
            if transaction['type'] == 'BORROW':
                book_id = transaction['book_id']
                genre = self.books[book_id]['genre']
                genre_count[genre] = genre_count.get(genre, 0) + 1
        
        if not genre_count:
            print("No borrowing data available")
            return None
        
        # Find most popular genre
        most_popular = max(genre_count, key=genre_count.get)
        max_count = genre_count[most_popular]
        
        print(f"\nMOST POPULAR GENRE: {most_popular}")
        print(f"   Total borrows: {max_count}")
        print("\nAll genre statistics:")
        print("-" * 30)
        for genre, count in sorted(genre_count.items(), key=lambda x: x[1], reverse=True):
            print(f"{genre}: {count} borrows")
        
        return most_popular
    
    def show_transaction_history(self, limit: int = 10):
        """Show recent transaction history"""
        if not self.borrow_log:
            print("No transaction history available")
            return
        
        print(f"\nRECENT TRANSACTIONS (Last {min(limit, len(self.borrow_log))}):")
        print("-" * 80)
        
        recent_transactions = self.borrow_log[-limit:]
        for transaction in reversed(recent_transactions):
            action = "BORROWED" if transaction['type'] == 'BORROW' else "RETURNED"
            print(f"{transaction['date']} | {action}")
            print(f"   Member: {transaction['member_name']} (ID: {transaction['member_id']})")
            print(f"   Book: {transaction['book_title']} (ID: {transaction['book_id']})")
            print()
    
    # ==================== UTILITY FUNCTIONS ====================
    
    def get_library_stats(self):
        """Display comprehensive library statistics"""
        total_books = len(self.books)
        available_books = sum(1 for book in self.books.values() if book['availability'] == 'Available')
        issued_books = total_books - available_books
        total_members = len(self.members)
        active_members = sum(1 for member in self.members.values() if member['borrowed_books'])
        total_transactions = len(self.borrow_log)
        
        print("\nLIBRARY STATISTICS:")
        print("=" * 40)
        print(f"Total Books: {total_books}")
        print(f"Available Books: {available_books}")
        print(f"Issued Books: {issued_books}")
        print(f"Total Members: {total_members}")
        print(f"Active Members: {active_members}")
        print(f"Total Transactions: {total_transactions}")
        print("=" * 40)


# ==================== DEMO FUNCTIONS ====================

def demo_library_system():
    """Comprehensive demo of the library system"""
    print("Starting Library Management System Demo...")
    print("=" * 60)
    
    # Initialize system
    library = LibraryManagementSystem()
    
    # Add sample books
    print("\n1. ADDING SAMPLE BOOKS:")
    library.add_book("To Kill a Mockingbird", "Harper Lee", "Fiction")
    library.add_book("1984", "George Orwell", "Dystopian Fiction")
    library.add_book("The Great Gatsby", "F. Scott Fitzgerald", "Fiction")
    library.add_book("Python Programming", "John Smith", "Technology")
    library.add_book("Data Science Handbook", "Jake VanderPlas", "Technology")
    library.add_book("The Hobbit", "J.R.R. Tolkien", "Fantasy")
    
    # Register sample members
    print("\n2. REGISTERING SAMPLE MEMBERS:")
    library.register_member("Alice Johnson", 28, "alice@email.com")
    library.register_member("Bob Smith", 35, "bob@email.com")
    library.register_member("Carol Davis", 22, "carol@email.com")
    
    # Display initial state
    library.display_all_books()
    library.display_all_members()
    
    # Test borrowing
    print("\n3. TESTING BOOK BORROWING:")
    library.borrow_book(1, 1)  # Alice borrows "To Kill a Mockingbird"
    library.borrow_book(1, 4)  # Alice borrows "Python Programming"
    library.borrow_book(2, 2)  # Bob borrows "1984"
    library.borrow_book(3, 6)  # Carol borrows "The Hobbit"
    
    # Try to borrow already issued book
    print("\n4. TESTING ERROR HANDLING:")
    library.borrow_book(2, 1)  # Bob tries to borrow already issued book
    
    # Show current state
    print("\n5. CURRENT LIBRARY STATE:")
    library.display_all_books()
    library.list_members_with_borrowed_books()
    
    # Test searching
    print("\n6. TESTING SEARCH FUNCTIONS:")
    library.search_books_by_title("Python")
    library.search_books_by_author("George Orwell")
    library.show_available_books_by_genre("Fiction")
    
    # Test returns
    print("\n7. TESTING BOOK RETURNS:")
    library.return_book(1, 1)  # Alice returns "To Kill a Mockingbird"
    library.return_book(2, 2)  # Bob returns "1984"
    
    # Show reports
    print("\n8. GENERATING REPORTS:")
    library.get_most_popular_genre()
    library.show_transaction_history()
    library.get_library_stats()
    
    print("\nDemo completed successfully!")
    return library

# Run the demo when script is executed
if __name__ == "__main__":
    demo_library = demo_library_system()