-- ==========================================
-- ONLINE BOOK STORE MANAGEMENT SYSTEM SCHEMA
-- ==========================================
create database book_store_db;

use book_store_db;


-- 1. Create Book Table
CREATE TABLE IF NOT EXISTS books (
    Book_ID INTEGER PRIMARY KEY AUTO_INCREMENT,
    Book_Name TEXT NOT NULL,
    Author_Name TEXT NOT NULL,
    Price REAL NOT NULL,
    Stock INTEGER NOT NULL
);

-- 2. Create Customer Table
CREATE TABLE IF NOT EXISTS customers (
    Customer_ID INTEGER PRIMARY KEY AUTO_INCREMENT,
    Customer_Name VARCHAR(150) UNIQUE NOT NULL,
    Email VARCHAR(150) UNIQUE NOT NULL
);

-- 3. Create Order Table
CREATE TABLE IF NOT EXISTS orders (
    Order_ID INTEGER PRIMARY KEY AUTO_INCREMENT,
    Customer_ID INTEGER NOT NULL,
    Book_ID INTEGER NOT NULL,
    Quantity INTEGER NOT NULL,
    Total_Amount REAL NOT NULL,
    FOREIGN KEY (Customer_ID) REFERENCES customers(Customer_ID),
    FOREIGN KEY (Book_ID) REFERENCES books(Book_ID)
);

-- ==========================================
-- INSERT SAMPLE DATA RECORDS
-- ==========================================

-- Insert Default books Records
INSERT INTO books (Book_Name, Author_Name, Price, Stock) VALUES 
('Rich Dad Poor Dad', 'Robert T. Kiyosaki', 399.00, 12), 
('Think and Grow Rich', 'Napoleon Hill', 250.00, 15),
('Wings of Fire', 'A. P. J. Abdul Kalam', 350.00, 5);

-- Insert Default customers Records
INSERT INTO customers (Customer_Name, Email) VALUES 
('Murthy', 'murthy@gmail.com'),
('Raja', 'raja@gmail.com');

-- Insert Sample Transaction Record
INSERT INTO orders (Customer_ID, Book_ID, Quantity, Total_Amount) 
VALUES (1, 1, 1, 399.00);


