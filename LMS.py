import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import backend
# ---------- Function for Manage Books Window ----------
class ManageBooksWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Books")
        self.root.geometry("800x500")
        self.root.configure(bg="#f0f0f0")
        
        tk.Label(self.root, text="Manage Books", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="black").pack(pady=10)

        entry_frame = tk.Frame(self.root, bg="#f0f0f0")
        entry_frame.pack(pady=10)

        tk.Label(entry_frame, text="Title:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.title_entry = tk.Entry(entry_frame, width=30)
        self.title_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(entry_frame, text="Author:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.author_entry = tk.Entry(entry_frame, width=30)
        self.author_entry.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(entry_frame, text="Category:", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.category_entry = tk.Entry(entry_frame, width=30)
        self.category_entry.grid(row=2, column=1, padx=10, pady=5)

        tk.Label(entry_frame, text="Quantity:", font=("Arial", 12), bg="#f0f0f0").grid(row=3, column=0, padx=10, pady=5, sticky='e')
        self.quantity_entry = tk.Entry(entry_frame, width=30)
        self.quantity_entry.grid(row=3, column=1, padx=10, pady=5)

        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Add Book", command=self.add_book, bg="green", fg="white", font=("Arial", 12)).pack(side="left", padx=10)
        tk.Button(button_frame, text="Delete Selected Book", command=self.delete_book, bg="red", fg="white", font=("Arial", 12)).pack(side="left", padx=10)

        self.books_treeview = ttk.Treeview(self.root, columns=("ID", "Title", "Author", "Category", "Quantity"), show='headings')
        self.books_treeview.heading("ID", text="ID")
        self.books_treeview.heading("Title", text="Title")
        self.books_treeview.heading("Author", text="Author")
        self.books_treeview.heading("Category", text="Category")
        self.books_treeview.heading("Quantity", text="Quantity")
        self.books_treeview.pack(expand=True, fill="both", pady=20)
        
        self.populate_books()

    def populate_books(self):
        for row in self.books_treeview.get_children():
            self.books_treeview.delete(row)
        for book in backend.fetch_books():
            self.books_treeview.insert('', 'end', values=book)

    def refresh_books(self):
        self.populate_books()

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        category = self.category_entry.get()
        quantity = self.quantity_entry.get()

        if title and author and category and quantity.isdigit():
            backend.add_book(title, author, category, int(quantity))
            messagebox.showinfo("Success", "Book added successfully!")
            self.refresh_books()
    
    def delete_book(self):
        selected = self.books_treeview.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "No book selected.")
            return
        book_id = self.books_treeview.item(selected[0])['values'][0]
        backend.delete_book(book_id)
        messagebox.showinfo("Success", "Book deleted successfully!")
        self.refresh_books()
    
# ---------- Function for Admin Dashboard ---------
from backend import get_total_books, get_total_categories, get_total_authors, get_issued_books_count, fetch_books, fetch_categories, fetch_authors, fetch_issued_books

def open_admin_dashboard():
    dashboard = tk.Toplevel()  
    dashboard.title("Admin Dashboard")
    dashboard.geometry("1024x600")
    dashboard.configure(bg="#F0F2F5")

    top_frame = tk.Frame(dashboard, bg="#2c2c2c", height=40)
    top_frame.pack(fill="x")

    tk.Label(top_frame, text="Admin Dashboard", fg="white", bg="#2c2c2c", font=("Arial", 12, "bold")).pack(side="left", padx=20)
    tk.Label(top_frame, text="Welcome: admin", fg="white", bg="#2c2c2c", font=("Arial", 10)).pack(side="left", padx=10)
    tk.Label(top_frame, text="Email: admin@gmail.com", fg="white", bg="#2c2c2c", font=("Arial", 10)).pack(side="left", padx=10)

    tk.Button(dashboard, text="Logout", bg="black", fg="white", font=("Arial", 10), cursor="hand2", bd=0,
              activebackground="black", command=dashboard.destroy).place(x=850, y=3)

    info_boxes = [
        {"title": "Total Book", "text": f"No of books available: {get_total_books()}", "color": "green", "button_text": "View Books", "command": view_books},
        {"title": "Book Categories", "text": f"No of Book's Categories: {get_total_categories()}", "color": "orange", "button_text": "View Categories", "command": view_categories},
        {"title": "No. of Authors", "text": f"No of Authors: {get_total_authors()}", "color": "blue", "button_text": "View Authors", "command": view_authors},
        {"title": "Book Issued", "text": f"No of book issued: {get_issued_books_count()}", "color": "purple", "button_text": "Issued Books", "command": view_issued_books},
    ]

    positions = [(0.1, 0.3), (0.4, 0.3), (0.7, 0.3), (0.1, 0.6)]

    for i, box in enumerate(info_boxes):
        frame = tk.Frame(dashboard, bg="white", bd=2, relief="ridge")
        frame.place(relx=positions[i][0], rely=positions[i][1], width=220, height=100)
        tk.Label(frame, text=box["title"], font=("Arial", 12, "bold"), bg="white").pack(anchor="w", padx=10, pady=5)
        tk.Label(frame, text=box["text"], font=("Arial", 10), bg="white").pack(anchor="w", padx=10)
        tk.Button(frame, text=box["button_text"], bg=box["color"], fg="white", font=("Arial", 10), command=box["command"]).pack(pady=5)

    bottom_frame = tk.Frame(dashboard, bg="white")
    bottom_frame.pack(side="bottom", pady=40)

    tk.Button(
        bottom_frame,
        text="Manage Books",
        font=("Arial", 14),
        bg="#2196F3",
        fg="white",
        width=15,
        command=open_manage_books  
    ).grid(row=0, column=1, padx=20)

def open_manage_books():
    new_window = tk.Toplevel() 
    ManageBooksWindow(new_window)  

def view_books():
    books_window = tk.Toplevel()
    books_window.title("Books")
    books_window.geometry("800x500")
    books_window.configure(bg="#f0f0f0")

    books_treeview = ttk.Treeview(books_window, columns=("ID", "Title", "Author", "Category", "Quantity"), show='headings')
    books_treeview.heading("ID", text="ID")
    books_treeview.heading("Title", text="Title")
    books_treeview.heading("Author", text="Author")
    books_treeview.heading("Category", text="Category")
    books_treeview.heading("Quantity", text="Quantity")
    books_treeview.pack(expand=True, fill="both", pady=20)

    books = fetch_books()
    if books:
        for book in books:
            books_treeview.insert('', 'end', values=book)
    else:
        print("No books found.")

def view_categories():
    categories_window = tk.Toplevel()
    categories_window.title("Categories")
    categories_window.geometry("600x400")
    categories_window.configure(bg="#f0f0f0")
    
    categories_treeview = ttk.Treeview(categories_window, columns=("Category"), show='headings')
    categories_treeview.heading("Category", text="Category")
    categories_treeview.pack(expand=True, fill="both", pady=20)

    categories = fetch_categories()  
    if categories:  
        for category in categories:
            categories_treeview.insert('', 'end', values=(category[0],))
    else:
        print("No categories found.")  

def view_authors():
    authors_window = tk.Toplevel()
    authors_window.title("Authors")
    authors_window.geometry("600x400")
    authors_window.configure(bg="#f0f0f0")
    
    authors_treeview = ttk.Treeview(authors_window, columns=("Author"), show='headings')
    authors_treeview.heading("Author", text="Author")
    authors_treeview.pack(expand=True, fill="both", pady=20)

    authors = fetch_authors()  
    if authors:
        for author in authors:
            authors_treeview.insert('', 'end', values=(author[0],))
    else:
        print("No authors found.")  

def view_issued_books():
    issued_books_window = tk.Toplevel()
    issued_books_window.title("Issued Books")
    issued_books_window.geometry("800x500")
    issued_books_window.configure(bg="#f0f0f0")
    
    issued_books_treeview = ttk.Treeview(issued_books_window, columns=("ID", "Book Title", "Issued To", "Issue Date"), show='headings')
    issued_books_treeview.heading("ID", text="ID")
    issued_books_treeview.heading("Book Title", text="Book Title")
    issued_books_treeview.heading("Issued To", text="Issued To")
    issued_books_treeview.heading("Issue Date", text="Issue Date")
    issued_books_treeview.pack(expand=True, fill="both", pady=20)

    issued_books = fetch_issued_books()  
    if issued_books: 
        for issued_book in issued_books:
            issued_books_treeview.insert('', 'end', values=issued_book)
    else:
        print("No issued books found.")  

# ---------- Function for Login ----------
from backend import validate_admin

def login():
    email = email_entry.get()
    password = password_entry.get()

    if validate_admin(email, password):
        messagebox.showinfo("Login Success", "Welcome Admin!")
        open_admin_dashboard()
    else:
        messagebox.showerror("Login Failed", "Invalid email or password")
root = tk.Tk()
root.title("Library Management System")
root.geometry("1024x768")

try:
    bg_image = Image.open("background.jpg")
    bg_image = bg_image.resize((1024, 768), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(root, image=bg_photo)
    bg_label.place(relwidth=1, relheight=1)
except Exception as e:
    messagebox.showerror("Error", f"Background image not found: {e}")

info_frame = tk.Frame(root, bg="white", bd=2)
info_frame.place(x=50, y=150, width=350, height=350)

tk.Label(info_frame, text="Today's Quote", font=("Arial", 16, "bold"), bg="white", anchor="w").pack(pady=(10, 0), padx=10, anchor="w")
tk.Label(info_frame, text="“There is more treasure in books than in all\nthe pirate's loot on Treasure Island”\n~ Walt Disney", 
         font=("Arial", 10), bg="white", justify="left", anchor="w").pack(pady=(0, 10), padx=10, anchor="w")
tk.Label(info_frame, text="Library Timing:", font=("Arial", 16, "bold"), bg="white", anchor="w").pack(pady=(0, 5), padx=10, anchor="w")
tk.Label(info_frame, text="• Opening: 9:00 AM\n• Closing: 12:00 PM", 
         font=("Arial", 10), bg="white", justify="left", anchor="w").pack(pady=(0, 10), padx=10, anchor="w")
tk.Label(info_frame, text="What We Provide:", font=("Arial", 16, "bold"), bg="white", anchor="w").pack(pady=(0, 5), padx=10, anchor="w")
tk.Label(info_frame, text="✔ AC Rooms\n✔ Free Wi-Fi\n✔ Learning Environment\n✔ Discussion Room\n✔ Free Electricity",
         font=("Arial", 11), bg="white", justify="left", anchor="w").pack(pady=(0, 10), padx=10, anchor="w")

frame = tk.Frame(root, bg="#ffffff", bd=2)
frame.place(x=450, y=200, width=600, height=400)

tk.Label(frame, text="Login Form", font=("Arial", 20, "bold"), bg="white").pack(pady=10)

tk.Label(frame, text="Email ID:", font=("Arial", 12), bg="white").pack()
email_entry = tk.Entry(frame, width=40)
email_entry.pack(pady=5)

tk.Label(frame, text="Password:", font=("Arial", 12), bg="white").pack()
password_entry = tk.Entry(frame, width=40, show="*")
password_entry.pack(pady=5)

tk.Button(frame, text="Login", font=("Arial", 12), bg="blue", fg="white", command=login).pack(pady=10)

root.mainloop()
