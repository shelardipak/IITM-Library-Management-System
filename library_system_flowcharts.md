# 🏛️ City Library Management System - Flow Diagrams

This document contains comprehensive Mermaid flow diagrams for the Library Management System.

---

## 1. System Overview - Main Flow

```mermaid
flowchart TD
    Start([Start Library System]) --> Init[Initialize System<br/>- Books Dictionary<br/>- Members Dictionary<br/>- Transaction Log]
    Init --> MainMenu{Main Menu}
    
    MainMenu -->|Book Operations| BookMenu[Book Management]
    MainMenu -->|Member Operations| MemberMenu[Member Management]
    MainMenu -->|Transactions| TransMenu[Borrow/Return]
    MainMenu -->|Reports| ReportMenu[Reports & Analytics]
    MainMenu -->|Exit| End([End])
    
    BookMenu --> BookOps{Choose Operation}
    BookOps -->|Add Book| AddBook[Add New Book]
    BookOps -->|Display Books| ShowBooks[Display All Books]
    BookOps -->|Search| SearchBook[Search Books]
    AddBook --> MainMenu
    ShowBooks --> MainMenu
    SearchBook --> MainMenu
    
    MemberMenu --> MemberOps{Choose Operation}
    MemberOps -->|Register| RegMember[Register New Member]
    MemberOps -->|Display| ShowMembers[Display All Members]
    RegMember --> MainMenu
    ShowMembers --> MainMenu
    
    TransMenu --> TransOps{Choose Operation}
    TransOps -->|Borrow| BorrowFlow[Borrow Book Flow]
    TransOps -->|Return| ReturnFlow[Return Book Flow]
    BorrowFlow --> MainMenu
    ReturnFlow --> MainMenu
    
    ReportMenu --> ReportOps{Choose Report}
    ReportOps -->|Genre Report| GenreReport[Available Books by Genre]
    ReportOps -->|Member Report| MemberReport[Members with Books]
    ReportOps -->|Popular Genre| PopGenre[Most Popular Genre]
    ReportOps -->|Statistics| Stats[Library Statistics]
    ReportOps -->|Transaction History| TransHist[Transaction History]
    GenreReport --> MainMenu
    MemberReport --> MainMenu
    PopGenre --> MainMenu
    Stats --> MainMenu
    TransHist --> MainMenu
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style MainMenu fill:#87CEEB
    style BookMenu fill:#FFD700
    style MemberMenu fill:#FFA500
    style TransMenu fill:#FF6347
    style ReportMenu fill:#9370DB
```

---

## 2. Add Book Flow

```mermaid
flowchart TD
    Start([Start: Add Book]) --> Input[Input Book Details<br/>- Title<br/>- Author<br/>- Genre]
    Input --> GenID[Generate Auto Book ID]
    GenID --> CreateRecord[Create Book Record<br/>- book_id<br/>- title<br/>- author<br/>- genre<br/>- availability: Available<br/>- borrowed_by: None<br/>- date_added]
    CreateRecord --> Store[Store in Books Dictionary]
    Store --> Increment[Increment next_book_id]
    Increment --> Success[Display Success Message<br/>with Book ID]
    Success --> End([End])
    
    style Start fill:#90EE90
    style End fill:#90EE90
    style Success fill:#98FB98
```

---

## 3. Register Member Flow

```mermaid
flowchart TD
    Start([Start: Register Member]) --> Input[Input Member Details<br/>- Name<br/>- Age<br/>- Contact Info]
    Input --> GenID[Generate Auto Member ID]
    GenID --> CreateRecord[Create Member Record<br/>- member_id<br/>- name<br/>- age<br/>- contact<br/>- borrowed_books: empty list<br/>- registration_date]
    CreateRecord --> Store[Store in Members Dictionary]
    Store --> Increment[Increment next_member_id]
    Increment --> Success[Display Success Message<br/>with Member ID]
    Success --> End([End])
    
    style Start fill:#90EE90
    style End fill:#90EE90
    style Success fill:#98FB98
```

---

## 4. Borrow Book Flow (Detailed)

```mermaid
flowchart TD
    Start([Start: Borrow Book]) --> Input[Input Member ID<br/>and Book ID]
    Input --> ValidateMember{Member ID<br/>Exists?}
    
    ValidateMember -->|No| ErrorMember[Error: Member Not Found]
    ValidateMember -->|Yes| ValidateBook{Book ID<br/>Exists?}
    
    ValidateBook -->|No| ErrorBook[Error: Book Not Found]
    ValidateBook -->|Yes| CheckAvail{Book<br/>Available?}
    
    CheckAvail -->|No| ErrorIssued[Error: Book Already Issued]
    CheckAvail -->|Yes| UpdateBook[Update Book Record<br/>- availability: Issued<br/>- borrowed_by: member_id]
    
    UpdateBook --> UpdateMember[Update Member Record<br/>Add book_id to borrowed_books list]
    UpdateMember --> CreateLog[Create Transaction Log<br/>- type: BORROW<br/>- member_id & name<br/>- book_id & title<br/>- timestamp]
    CreateLog --> AddLog[Add to borrow_log]
    AddLog --> Success[Display Success Message<br/>Book borrowed successfully]
    
    ErrorMember --> End([End])
    ErrorBook --> End
    ErrorIssued --> End
    Success --> End
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style Success fill:#98FB98
    style ErrorMember fill:#FF6B6B
    style ErrorBook fill:#FF6B6B
    style ErrorIssued fill:#FF6B6B
    style CheckAvail fill:#FFD700
```

---

## 5. Return Book Flow (Detailed)

```mermaid
flowchart TD
    Start([Start: Return Book]) --> Input[Input Member ID<br/>and Book ID]
    Input --> ValidateMember{Member ID<br/>Exists?}
    
    ValidateMember -->|No| ErrorMember[Error: Member Not Found]
    ValidateMember -->|Yes| ValidateBook{Book ID<br/>Exists?}
    
    ValidateBook -->|No| ErrorBook[Error: Book Not Found]
    ValidateBook -->|Yes| CheckBorrowed{Book in Member's<br/>Borrowed List?}
    
    CheckBorrowed -->|No| ErrorNotBorrowed[Error: Book Not Borrowed<br/>by This Member]
    CheckBorrowed -->|Yes| UpdateBook[Update Book Record<br/>- availability: Available<br/>- borrowed_by: None]
    
    UpdateBook --> UpdateMember[Update Member Record<br/>Remove book_id from borrowed_books]
    UpdateMember --> CreateLog[Create Transaction Log<br/>- type: RETURN<br/>- member_id & name<br/>- book_id & title<br/>- timestamp]
    CreateLog --> AddLog[Add to borrow_log]
    AddLog --> Success[Display Success Message<br/>Book returned successfully]
    
    ErrorMember --> End([End])
    ErrorBook --> End
    ErrorNotBorrowed --> End
    Success --> End
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style Success fill:#98FB98
    style ErrorMember fill:#FF6B6B
    style ErrorBook fill:#FF6B6B
    style ErrorNotBorrowed fill:#FF6B6B
    style CheckBorrowed fill:#FFD700
```

---

## 6. Search Books Flow

```mermaid
flowchart TD
    Start([Start: Search Books]) --> Choice{Search By?}
    
    Choice -->|Title| InputTitle[Input Search Title]
    Choice -->|Author| InputAuthor[Input Search Author]
    Choice -->|Genre| InputGenre[Input Search Genre]
    
    InputTitle --> SearchTitle[Iterate Through Books<br/>Match title substring<br/>case-insensitive]
    InputAuthor --> SearchAuthor[Iterate Through Books<br/>Match author substring<br/>case-insensitive]
    InputGenre --> SearchGenre[Iterate Through Books<br/>Match genre substring<br/>Filter by Available status]
    
    SearchTitle --> CollectResults1[Collect Matching Books]
    SearchAuthor --> CollectResults2[Collect Matching Books]
    SearchGenre --> CollectResults3[Collect Available Books]
    
    CollectResults1 --> CheckResults1{Results<br/>Found?}
    CollectResults2 --> CheckResults2{Results<br/>Found?}
    CollectResults3 --> CheckResults3{Results<br/>Found?}
    
    CheckResults1 -->|Yes| DisplayResults1[Display Book Details<br/>with Availability Status]
    CheckResults1 -->|No| NoResults1[Display: No Books Found]
    
    CheckResults2 -->|Yes| DisplayResults2[Display Book Details<br/>with Availability Status]
    CheckResults2 -->|No| NoResults2[Display: No Books Found]
    
    CheckResults3 -->|Yes| DisplayResults3[Display Available Books]
    CheckResults3 -->|No| NoResults3[Display: No Available Books]
    
    DisplayResults1 --> End([End])
    DisplayResults2 --> End
    DisplayResults3 --> End
    NoResults1 --> End
    NoResults2 --> End
    NoResults3 --> End
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style Choice fill:#87CEEB
```

---

## 7. Most Popular Genre Analysis Flow

```mermaid
flowchart TD
    Start([Start: Get Popular Genre]) --> CheckLog{Transaction<br/>Log Empty?}
    
    CheckLog -->|Yes| ErrorNoData[Error: No Borrowing<br/>History Available]
    CheckLog -->|No| InitDict[Initialize genre_count<br/>Dictionary]
    
    InitDict --> IterateLog[Iterate Through<br/>borrow_log]
    IterateLog --> CheckType{Transaction<br/>Type = BORROW?}
    
    CheckType -->|No| NextTrans[Next Transaction]
    CheckType -->|Yes| GetGenre[Get Book Genre<br/>from book_id]
    
    GetGenre --> CountGenre[Increment Genre Count<br/>in genre_count dict]
    CountGenre --> NextTrans
    
    NextTrans --> MoreTrans{More<br/>Transactions?}
    MoreTrans -->|Yes| IterateLog
    MoreTrans -->|No| CheckCounts{Genre Counts<br/>Available?}
    
    CheckCounts -->|No| ErrorNoData
    CheckCounts -->|Yes| FindMax[Find Genre with<br/>Maximum Count]
    
    FindMax --> DisplayResult[Display Most Popular Genre<br/>with Borrow Count]
    DisplayResult --> DisplayAll[Display All Genre Statistics<br/>Sorted by Count]
    DisplayAll --> End([End])
    
    ErrorNoData --> End
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style DisplayResult fill:#98FB98
    style ErrorNoData fill:#FF6B6B
```

---

## 8. Library Statistics Flow

```mermaid
flowchart TD
    Start([Start: Get Statistics]) --> CountBooks[Count Total Books<br/>from books dictionary]
    CountBooks --> CountAvail[Count Available Books<br/>availability = Available]
    CountAvail --> CalcIssued[Calculate Issued Books<br/>total - available]
    CalcIssued --> CountMembers[Count Total Members<br/>from members dictionary]
    CountMembers --> CountActive[Count Active Members<br/>members with borrowed_books]
    CountActive --> CountTrans[Count Total Transactions<br/>from borrow_log]
    CountTrans --> Display[Display Statistics:<br/>- Total Books<br/>- Available Books<br/>- Issued Books<br/>- Total Members<br/>- Active Members<br/>- Total Transactions]
    Display --> End([End])
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style Display fill:#98FB98
```

---

## 9. Data Structure Diagram

```mermaid
graph TB
    subgraph Library System
        LMS[LibraryManagementSystem]
        
        subgraph Data Storage
            Books[books: Dictionary]
            Members[members: Dictionary]
            Log[borrow_log: List]
        end
        
        subgraph ID Counters
            NextBook[next_book_id: int]
            NextMember[next_member_id: int]
        end
        
        LMS --> Books
        LMS --> Members
        LMS --> Log
        LMS --> NextBook
        LMS --> NextMember
    end
    
    subgraph Book Record Structure
        BookID[book_id: int]
        Title[title: str]
        Author[author: str]
        Genre[genre: str]
        Avail[availability: str]
        BorrowedBy[borrowed_by: int/None]
        DateAdded[date_added: str]
    end
    
    Books --> BookID
    
    subgraph Member Record Structure
        MemberID[member_id: int]
        Name[name: str]
        Age[age: int]
        Contact[contact: str]
        BorrowedBooks[borrowed_books: List]
        RegDate[registration_date: str]
    end
    
    Members --> MemberID
    
    subgraph Transaction Log Structure
        TransType[type: str BORROW/RETURN]
        TransMemberID[member_id: int]
        TransMemberName[member_name: str]
        TransBookID[book_id: int]
        TransBookTitle[book_title: str]
        TransDate[date: str timestamp]
    end
    
    Log --> TransType
    
    style LMS fill:#87CEEB
    style Books fill:#FFD700
    style Members fill:#FFA500
    style Log fill:#FF6347
```

---

## 10. Complete System Architecture

```mermaid
graph TD
    subgraph User Interface Layer
        UI[User Interface<br/>Jupyter Notebook / Console]
    end
    
    subgraph Business Logic Layer
        LMS[Library Management System Class]
        
        subgraph Book Operations
            AddBook[add_book]
            DisplayBooks[display_all_books]
            SearchTitle[search_books_by_title]
            SearchAuthor[search_books_by_author]
            SearchGenre[show_available_books_by_genre]
        end
        
        subgraph Member Operations
            RegMember[register_member]
            DisplayMembers[display_all_members]
            ListActive[list_members_with_borrowed_books]
        end
        
        subgraph Transaction Operations
            Borrow[borrow_book]
            Return[return_book]
        end
        
        subgraph Report Operations
            PopGenre[get_most_popular_genre]
            TransHistory[show_transaction_history]
            Stats[get_library_stats]
        end
    end
    
    subgraph Data Layer
        BooksDB[(Books Dictionary)]
        MembersDB[(Members Dictionary)]
        LogDB[(Transaction Log)]
    end
    
    UI --> LMS
    
    LMS --> AddBook
    LMS --> DisplayBooks
    LMS --> SearchTitle
    LMS --> SearchAuthor
    LMS --> SearchGenre
    LMS --> RegMember
    LMS --> DisplayMembers
    LMS --> ListActive
    LMS --> Borrow
    LMS --> Return
    LMS --> PopGenre
    LMS --> TransHistory
    LMS --> Stats
    
    AddBook --> BooksDB
    DisplayBooks --> BooksDB
    SearchTitle --> BooksDB
    SearchAuthor --> BooksDB
    SearchGenre --> BooksDB
    
    RegMember --> MembersDB
    DisplayMembers --> MembersDB
    ListActive --> MembersDB
    
    Borrow --> BooksDB
    Borrow --> MembersDB
    Borrow --> LogDB
    
    Return --> BooksDB
    Return --> MembersDB
    Return --> LogDB
    
    PopGenre --> LogDB
    PopGenre --> BooksDB
    TransHistory --> LogDB
    Stats --> BooksDB
    Stats --> MembersDB
    Stats --> LogDB
    
    style UI fill:#90EE90
    style LMS fill:#87CEEB
    style BooksDB fill:#FFD700
    style MembersDB fill:#FFA500
    style LogDB fill:#FF6347
```

---

## 11. Transaction Validation Flow

```mermaid
flowchart TD
    Start([Transaction Request]) --> Type{Transaction<br/>Type?}
    
    Type -->|Borrow| BorrowValidation
    Type -->|Return| ReturnValidation
    
    subgraph BorrowValidation[Borrow Validation Chain]
        B1{Member<br/>Exists?}
        B2{Book<br/>Exists?}
        B3{Book<br/>Available?}
        
        B1 -->|No| BError1[❌ Invalid Member]
        B1 -->|Yes| B2
        B2 -->|No| BError2[❌ Invalid Book]
        B2 -->|Yes| B3
        B3 -->|No| BError3[❌ Book Not Available]
        B3 -->|Yes| BSuccess[✅ Process Borrow]
    end
    
    subgraph ReturnValidation[Return Validation Chain]
        R1{Member<br/>Exists?}
        R2{Book<br/>Exists?}
        R3{Book Borrowed<br/>by Member?}
        
        R1 -->|No| RError1[❌ Invalid Member]
        R1 -->|Yes| R2
        R2 -->|No| RError2[❌ Invalid Book]
        R2 -->|Yes| R3
        R3 -->|No| RError3[❌ Book Not Borrowed<br/>by This Member]
        R3 -->|Yes| RSuccess[✅ Process Return]
    end
    
    BSuccess --> UpdateRecords[Update Book & Member Records]
    RSuccess --> UpdateRecords
    
    UpdateRecords --> LogTransaction[Log Transaction]
    LogTransaction --> End([Transaction Complete])
    
    BError1 --> End
    BError2 --> End
    BError3 --> End
    RError1 --> End
    RError2 --> End
    RError3 --> End
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style BSuccess fill:#98FB98
    style RSuccess fill:#98FB98
    style BError1 fill:#FF6B6B
    style BError2 fill:#FF6B6B
    style BError3 fill:#FF6B6B
    style RError1 fill:#FF6B6B
    style RError2 fill:#FF6B6B
    style RError3 fill:#FF6B6B
```

---

## How to View These Diagrams

1. **In GitHub**: These Mermaid diagrams will render automatically when viewing this file on GitHub
2. **In VS Code**: Install the "Markdown Preview Mermaid Support" extension
3. **In Jupyter**: Use the `%%mermaid` magic command or install mermaid support
4. **Online**: Copy the code to [Mermaid Live Editor](https://mermaid.live/)

## Diagram Legend

- 🟢 Green: Start/Success states
- 🔵 Blue: Main processes/menus
- 🟡 Yellow: Decision points
- 🟠 Orange: Data operations
- 🔴 Red: Error states/End points
- 🟣 Purple: Report operations
