from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os
import crud
import database
import models
import schemas
from config import settings

app = FastAPI(title=settings.PROJECT_TITLE)

app.mount("/static", StaticFiles(directory="static"), name="static")

models.init_db()

def render_template(filename: str) -> str:
    path = os.path.join(settings.TEMPLATE_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


# API Controllers
@app.post("/api/books", tags=["Books Management"])
def api_add_book(Book_Name: str = Form(...), Author_Name: str = Form(...), Price: float = Form(...), Stock: int = Form(...)):
    book_schema = schemas.BookCreate(Book_Name=Book_Name, Author_Name=Author_Name, Price=Price, Stock=Stock)
    return crud.create_book(book_schema)

@app.get("/api/books", tags=["Books Management"])
def api_view_all_books():
    return crud.get_all_books()

@app.get("/api/books/{book_id}", tags=["Books Management"])
def api_search_book_by_id(book_id: int):
    return crud.get_book_by_id(book_id)

@app.put("/api/books/{book_id}/stock", tags=["Books Management"])
def api_update_book_stock(book_id: int, Stock: int = Form(...)):
    return crud.update_stock(book_id, Stock)

@app.delete("/api/books/{book_id}", tags=["Books Management"])
def api_delete_book(book_id: int):
    return crud.delete_book(book_id)

@app.post("/api/customers", tags=["Customers Management"])
def api_add_customer(Customer_Name: str = Form(...), Email: str = Form(...)):
    customer_schema = schemas.CustomerCreate(Customer_Name=Customer_Name, Email=Email)
    return crud.create_customer(customer_schema)

@app.get("/api/customers", tags=["Customers Management"])
def api_view_all_customers():
    # Calls the modular function from crud.py
    return crud.get_all_customers()



@app.post("/api/orders", tags=["Orders Management"])
def api_place_order(Customer_ID: int = Form(...), Book_ID: int = Form(...), Quantity: int = Form(...)):
    order_schema = schemas.OrderCreate(Customer_ID=Customer_ID, Book_ID=Book_ID, Quantity=Quantity)
    return crud.create_order(order_schema)

@app.get("/api/orders", tags=["Orders Management"])
def api_view_orders():
    return crud.get_all_orders()


# UI Pages
@app.get("/", response_class=HTMLResponse)
@app.get("/add-book-page", response_class=HTMLResponse)
def add_book_page(): return render_template("add_book.html")

@app.get("/book-list-page", response_class=HTMLResponse)
def book_list_page(): return render_template("book_list.html")

@app.get("/add-customer-page", response_class=HTMLResponse)
def add_customer_page(): return render_template("add_customer.html")

@app.get("/place-order-page", response_class=HTMLResponse)
def place_order_page(): return render_template("place_order.html")

@app.get("/orders-page", response_class=HTMLResponse)
def orders_page(): return render_template("orders.html")
