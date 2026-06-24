document.addEventListener("DOMContentLoaded", () => {
    // Detect which page is loaded and fetch the appropriate data dynamically
    if (document.getElementById("booksTableBody")) loadBooks();
    if (document.getElementById("ordersTableBody")) loadOrders();
    if (document.getElementById("customersTableBody")) loadCustomers();
    
    // Bind submission events
    setupFormInterceptor("bookForm", "/api/books", "POST");
    setupFormInterceptor("customerForm", "/api/customers", "POST");
    setupFormInterceptor("orderForm", "/api/orders", "POST", (data) => {
        alert(`Order Placed! Total Cost Calculation: $${data.total_amount.toFixed(2)}`);
    });
});

function setupFormInterceptor(formId, endpoint, method, successCallback = null) {
    const form = document.getElementById(formId);
    if (!form) return;

    form.addEventListener("submit", async (e) => {
        e.preventDefault();
        try {
            const response = await fetch(endpoint, {
                method: method,
                body: new FormData(form)
            });
            const data = await response.json();
            if (!response.ok) throw new Error(data.detail || "An error occurred.");
            
            if (successCallback) successCallback(data);
            else alert(data.message || "Operation completed successfully!");
            
            // Automatically refresh data tables if they are on the current view page
            if (document.getElementById("customersTableBody")) loadCustomers();
            if (document.getElementById("booksTableBody")) loadBooks();
            
            form.reset();
        } catch (error) {
            alert(`Error: ${error.message}`);
        }
    });
}

// REST Interface - Fetch and Display Customers
async function loadCustomers() {
    try {
        const response = await fetch("/api/customers");
        const customers = await response.json();
        const tbody = document.getElementById("customersTableBody");
        tbody.innerHTML = "";
        
        customers.forEach(cust => {
            tbody.innerHTML += `
                <tr>
                    <td>${cust.Customer_ID}</td>
                    <td><strong>${cust.Customer_Name}</strong></td>
                    <td>${cust.Email}</td>
                </tr>`;
        });
    } catch (err) {
        document.getElementById("customersTableBody").innerHTML = `<tr><td colspan="3" style="color:red;">Error loading customer profiles.</td></tr>`;
    }
}

// REST Interface - View All Inventory Records
async function loadBooks() {
    try {
        const response = await fetch("/api/books");
        const books = await response.json();
        renderBookRows(books);
    } catch (err) {
        document.getElementById("booksTableBody").innerHTML = `<tr><td colspan="6">Error loading data.</td></tr>`;
    }
}

function renderBookRows(books) {
    const tbody = document.getElementById("booksTableBody");
    tbody.innerHTML = "";
    const list = Array.isArray(books) ? books : [books];
    
    list.forEach(book => {
        if (!book.Book_ID) return;
        tbody.innerHTML += `
            <tr>
                <td>${book.Book_ID}</td>
                <td><strong>${book.Book_Name}</strong></td>
                <td>${book.Author_Name}</td>
                <td>$${book.Price.toFixed(2)}</td>
                <td>${book.Stock}</td>
                <td>
                    <button class="btn-update" onclick="promptStockUpdate(${book.Book_ID})">Update Stock</button>
                    <button class="btn-del" onclick="deleteBookItem(${book.Book_ID})">Delete</button>
                </td>
            </tr>`;
    });
}

async function searchBook() {
    const id = document.getElementById("searchId").value;
    if (!id) return loadBooks();
    try {
        const response = await fetch(`/api/books/${id}`);
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail);
        renderBookRows(data);
    } catch (err) { alert(err.message); }
}

async function promptStockUpdate(id) {
    const newStock = prompt("Enter new Stock Quantity:");
    if (newStock === null || newStock.trim() === "") return;
    try {
        const formData = new FormData();
        formData.append("Stock", newStock);
        const response = await fetch(`/api/books/${id}/stock`, { method: "PUT", body: formData });
        if (!response.ok) throw new Error("Could not update stock.");
        loadBooks();
    } catch (err) { alert(err.message); }
}

async function deleteBookItem(id) {
    if (!confirm("Delete this book?")) return;
    try {
        const response = await fetch(`/api/books/${id}`, { method: "DELETE" });
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail);
        loadBooks();
    } catch (err) { alert(err.message); }
}

async function loadOrders() {
    try {
        const response = await fetch("/api/orders");
        const orders = await response.json();
        const tbody = document.getElementById("ordersTableBody");
        tbody.innerHTML = "";
        orders.forEach(order => {
            tbody.innerHTML += `
                <tr>
                    <td>#${order.Order_ID}</td>
                    <td>${order.Customer_Name}</td>
                    <td>${order.Book_Name}</td>
                    <td>${order.Quantity}</td>
                    <td><strong>$${order.Total_Amount.toFixed(2)}</strong></td>
                </tr>`;
        });
    } catch (err) {
        document.getElementById("ordersTableBody").innerHTML = `<tr><td colspan="5">Error loading logs.</td></tr>`;
    }
}