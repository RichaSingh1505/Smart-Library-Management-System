CREATE DATABASE IF NOT EXISTS libraryyy;
USE libraryyy;

DROP TABLE IF EXISTS issued_books;
DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS authors;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS admin;

-- Create Admin Table
CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL
);

-- Insert Default Admin
INSERT INTO admin (email, password) VALUES ('admin@gmail.com', 'admin123');

-- Create Authors Table
CREATE TABLE authors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

-- Create Categories Table
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

-- Create Books Table (after authors & categories)
CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author_id INT,
    category_id INT,
    quantity INT DEFAULT 0,
    FOREIGN KEY (author_id) REFERENCES authors(id) ON DELETE SET NULL,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
);

-- Create Issued Books Table (after books)
CREATE TABLE issued_books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    issued_to VARCHAR(100) NOT NULL,
    issue_date DATE NOT NULL,
    return_date DATE,
    FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE
);

-- Insert Sample Authors
INSERT INTO authors (name) VALUES 
('J.K. Rowling'), 
('Stephen King'), 
('Yuval Noah Harari');

-- Insert Sample Categories
INSERT INTO categories (name) VALUES 
('Fiction'), 
('Science'), 
('History');

-- Insert Sample Books
INSERT INTO books (title, author_id, category_id, quantity) VALUES 
('Harry Potter', 1, 1, 10),
('The Shining', 2, 1, 5),
('Sapiens', 3, 2, 7);

-- Insert Sample Issued Books
INSERT INTO issued_books (book_id, issued_to, issue_date, return_date) VALUES
(1, 'Alice', '2024-04-21', NULL),
(2, 'Bob', '2024-04-22', NULL),
(3, 'Charlie', '2024-04-23', NULL);

-- Optional: View inserted data
SELECT * FROM admin;
SELECT * FROM authors;
SELECT * FROM categories;
SELECT * FROM books;
SELECT * FROM issued_books;

ALTER TABLE books 
ADD COLUMN category VARCHAR(255),
ADD COLUMN author VARCHAR(255),
ADD FOREIGN KEY (author_id) REFERENCES authors(id),
ADD FOREIGN KEY (category_id) REFERENCES categories(id);
ALTER TABLE issued_books ADD COLUMN book_title VARCHAR(255);
DESCRIBE books;

SHOW TABLES;

-- Join Tables
SELECT 
    ib.id AS issue_id,
    ib.book_id,
    b.title AS book_title,
    a.name AS author_name,
    c.name AS category_name,
    b.quantity,
    ib.issued_to,
    ib.issue_date,
    ib.return_date
FROM issued_books ib
JOIN books b ON ib.book_id = b.id
LEFT JOIN authors a ON b.author_id = a.id
LEFT JOIN categories c ON b.category_id = c.id;








