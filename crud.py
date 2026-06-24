# mysql connector for database connection
# HttpException for error handling in FastAPI
# get_db_connection is a utility function to establish a connection to the MySQL database.
# schemas is imported to use the data validation and serialization models defined in schemas.py.
import mysql.connector
from fastapi import HTTPException
from database import get_db_connection
import schemas

# --- BOOK CRUD OPERATIONS ---

# create_book is a function that takes a BookCreate schema object as input and inserts a new book
#  record into the 'books' table in the MySQL database.
#  It returns a success message upon successful insertion or raises an HTTPException 
# in case of an error.
def create_book(book: schemas.BookCreate):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        # Fixed table name to 'books'
        query = "INSERT INTO books (Book_Name, Author_Name, Price, Stock) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (book.Book_Name, book.Author_Name, book.Price, book.Stock))
        conn.commit()
        return {"message": "Book added successfully!"}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()
# get_all_books is a function that retrieves all book records from the 
# 'books' table in the MySQL database.
def get_all_books():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Fixed table name to 'books'
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    cursor.close()
    conn.close()
    return books

# get_book_by_id is a function that retrieves a specific book record from the
# 'books' table in the MySQL database based on the provided book_id.
def get_book_by_id(book_id: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Fixed table name to 'books'
    cursor.execute("SELECT * FROM books WHERE Book_ID = %s", (book_id,))
    book = cursor.fetchone()
    cursor.close()
    conn.close()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found.")
    return book

# update_stock is a function that updates the stock quantity of a specific book in the
# 'books' table in the MySQL database.
def update_stock(book_id: int, stock: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Fixed table name to 'books'
    cursor.execute("UPDATE books SET Stock = %s WHERE Book_ID = %s", (stock, book_id))
    updated = cursor.rowcount
    conn.commit()
    cursor.close()
    conn.close()
    if updated == 0:
        raise HTTPException(status_code=404, detail="Book item not found.")
    return {"message": "Stock updated successfully!"}


# delete_book is a function that deletes a specific book record from the
# 'books' table in the MySQL database based on the provided book_id.
def delete_book(book_id: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        # Fixed table name to 'books'
        cursor.execute("DELETE FROM books WHERE Book_ID = %s", (book_id,))
        deleted = cursor.rowcount
        conn.commit()
        if deleted == 0:
            raise HTTPException(status_code=404, detail="Book record not found.")
        return {"message": "Book deleted successfully!"}
    except mysql.connector.Error as e:
        if e.errno == 1451:
            raise HTTPException(status_code=400, detail="Cannot delete book linked to transactional customer orders.")
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()

# Customer CRUD Operations
# create_customer is a function that takes a CustomerCreate schema object
#  as input and inserts a new customer
def create_customer(customer: schemas.CustomerCreate):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        # Fixed table name to 'customers'
        query = "INSERT INTO customers (Customer_Name, Email) VALUES (%s, %s)"
        cursor.execute(query, (customer.Customer_Name, customer.Email))
        conn.commit()
        return {"message": "Customer profile registered successfully!"}
    except mysql.connector.Error as e:
        if e.errno == 1062:
            raise HTTPException(status_code=400, detail="Email or Customer Name is already active.")
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()

def api_view_all_customers():
    # Calls the modular function from crud.py
    return crud.get_all_customers()

def get_all_customers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        # Using alias mapping to easily match your frontend JavaScript keys
        query = "SELECT customer_id AS Customer_ID, customer_name AS Customer_Name, email AS Email FROM customers"
        cursor.execute(query)
        customers = cursor.fetchall()
        return customers
    except mysql.connector.Error as e:
        print(f"Database error inside get_all_customers: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

    

# --- ORDER CRUD OPERATIONS ---

def create_order(order: schemas.OrderCreate):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fixed table name to 'customers'
    cursor.execute("SELECT * FROM customers WHERE Customer_ID = %s", (order.Customer_ID,))
    cust = cursor.fetchone()
    if not cust:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Invalid Customer ID setup.")
        
    # Fixed table name to 'books'
    cursor.execute("SELECT * FROM books WHERE Book_ID = %s", (order.Book_ID,))
    bk = cursor.fetchone()
    if not bk:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Invalid Book ID setup.")
        
    if bk['Stock'] < order.Quantity:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=400, detail=f"Insufficient current stock: ({bk['Stock']} left).")
        
    total_amount = float(bk['Price']) * order.Quantity
    
    try:
        # Fixed table name to 'orders'
        order_query = "INSERT INTO orders (Customer_ID, Book_ID, Quantity, Total_Amount) VALUES (%s, %s, %s, %s)"
        cursor.execute(order_query, (order.Customer_ID, order.Book_ID, order.Quantity, total_amount))
        
        # Fixed table name to 'books'
        cursor.execute("UPDATE books SET Stock = Stock - %s WHERE Book_ID = %s", (order.Quantity, order.Book_ID))
        
        conn.commit()
        return {"message": "Order placed successfully!", "total_amount": total_amount}
    except mysql.connector.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()

def get_all_orders():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Updated column names to use exact lowercase matching from your SQL file
    query = """
        SELECT 
            o.order_id AS Order_ID, 
            c.customer_name AS Customer_Name, 
            b.book_name AS Book_Name, 
            o.quantity AS Quantity, 
            o.total_amount AS Total_Amount 
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        JOIN books b ON o.book_id = b.book_id
    """
    try:
        cursor.execute(query)
        orders = cursor.fetchall()
        return orders
    except Exception as e:
        print(f"Database error inside get_all_orders: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

