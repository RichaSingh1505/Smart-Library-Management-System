#  Smart Library Management System

A desktop-based Library Management System built with **Python (Tkinter) and MySQL**, featuring a graphical user interface for admin login, book management, author/category tracking, and issued book records — all connected to a real-time MySQL database.

---

##  Features

- **Admin Login** — Secure login with email and password validation against MySQL database
- **Admin Dashboard** — Real-time stats for total books, categories, authors, and issued books with quick-view buttons
- **Manage Books** — Add new books (with auto author/category creation) and delete existing ones via interactive table
- **View Books** — Full book listing with ID, Title, Author, Category, and Quantity using MySQL JOIN queries
- **View Authors** — Browse all registered authors in the system
- **View Categories** — Browse all book categories
- **Issued Books Tracker** — View all issued books with recipient name and issue date
- **Background UI** — Custom background image with a library info panel showing timings and facilities
- **Modular Architecture** — Clean separation between frontend (`LMS.py`) and backend (`backend.py`)

---

##  Tech Stack

| Layer | Technology |
|---|---|
| GUI | Python, Tkinter, ttk (Treeview) |
| Backend Logic | Python (OOP + functions) |
| Database | MySQL, mysql-connector-python |
| Image Handling | Pillow (PIL) |

---

##  Project Structure

```
LIBRARY MGMT SYSTEM/
│
├── LMS.py              # Frontend — all Tkinter UI windows & login logic
├── backend.py          # Backend — all MySQL database operations
├── SQL Queries.sql     # Complete database schema + sample data
├── background.jpg      # Main window background image
├── bookshelf.jpg       # Additional UI asset
│
└── Output/             # Screenshots of the running application
    ├── Screenshot (1426).png
    ├── Screenshot (1427).png
    ├── Screenshot (1428).png
    └── ...
```

---

##  Database Schema

### `admin` table
| Column | Type | Description |
|---|---|---|
| id | INT (PK) | Auto-increment |
| email | VARCHAR(100) | Admin email (unique) |
| password | VARCHAR(100) | Admin password |

**Default credentials:** `admin@gmail.com` / `admin123`

### `authors` table
| Column | Type | Description |
|---|---|---|
| id | INT (PK) | Auto-increment |
| name | VARCHAR(100) | Author name |

### `categories` table
| Column | Type | Description |
|---|---|---|
| id | INT (PK) | Auto-increment |
| name | VARCHAR(100) | Category name |

### `books` table
| Column | Type | Description |
|---|---|---|
| id | INT (PK) | Auto-increment |
| title | VARCHAR(255) | Book title |
| author_id | INT (FK) | References authors.id |
| category_id | INT (FK) | References categories.id |
| quantity | INT | Number of copies available |

### `issued_books` table
| Column | Type | Description |
|---|---|---|
| id | INT (PK) | Auto-increment |
| book_id | INT (FK) | References books.id (CASCADE DELETE) |
| issued_to | VARCHAR(100) | Name of person who borrowed |
| issue_date | DATE | Date of issue |
| return_date | DATE | Return date (nullable) |

---

##  Getting Started

### Prerequisites
- Python 3.8+
- MySQL (local)
- pip packages: `mysql-connector-python`, `Pillow`

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/library-management-system.git
cd library-management-system
```

### 2. Install Dependencies
```bash
pip install mysql-connector-python pillow
```

### 3. Setup the Database

Open MySQL and run the provided SQL file:
```bash
mysql -u root -p < "SQL Queries.sql"
```

Or manually run these core commands:
```sql
CREATE DATABASE IF NOT EXISTS libraryyy;
USE libraryyy;

CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL
);

INSERT INTO admin (email, password) VALUES ('admin@gmail.com', 'admin123');

CREATE TABLE authors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author_id INT,
    category_id INT,
    quantity INT DEFAULT 0,
    FOREIGN KEY (author_id) REFERENCES authors(id) ON DELETE SET NULL,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
);

CREATE TABLE issued_books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    issued_to VARCHAR(100) NOT NULL,
    issue_date DATE NOT NULL,
    return_date DATE,
    FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE
);
```

### 4. Configure Database Connection

In `backend.py`, update your MySQL credentials:
```python
def create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",   # ← update this
        database="libraryyy"
    )
```

### 5. Run the Application
```bash
python LMS.py
```

**Login with:**
- Email: `admin@gmail.com`
- Password: `admin123`

---

## Screens Overview
<img width="966" height="635" alt="image" src="https://github.com/user-attachments/assets/bbcc44cc-d71e-4efa-9656-cbc4d47ab512" />
<img width="963" height="490" alt="image" src="https://github.com/user-attachments/assets/581ddc87-8408-4327-b055-290c36dc6cc9" />
<img width="975" height="596" alt="image" src="https://github.com/user-attachments/assets/b49adec1-be23-4906-955d-e54eb6d78a18" />
<img width="454" height="384" alt="image" src="https://github.com/user-attachments/assets/fe902046-da34-4dc0-aada-bef7f5c49ffb" />
<img width="455" height="381" alt="image" src="https://github.com/user-attachments/assets/ae61082e-a464-4316-92a0-a539babbb24c" />
<img width="469" height="363" alt="image" src="https://github.com/user-attachments/assets/4cd9f785-3b55-4d4b-b69a-1f79d7ff0b16" />
<img width="490" height="364" alt="image" src="https://github.com/user-attachments/assets/bb21b8b3-05f5-417d-b9d2-32d3d7a31a6f" />
<img width="975" height="654" alt="image" src="https://github.com/user-attachments/assets/b5618b51-7b85-4a6a-9f89-7884726202c0" />

