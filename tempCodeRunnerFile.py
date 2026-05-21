import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import backend

# ---------- Function for Manage Books Window ----------
class ManageBooksWindow:
    def __init__(self, root):
        def populate_books(self):
            for row in self.tree.get_children():
                self.tree.delete(row)
        books = backend.fetch_books()
        for book in books:
            self.tree.insert('', 'end', values=book)

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        category = self.category_entry.get()
        quantity = self.quantity_entry.get()

        if not title or not quantity.isdigit():
            messagebox.showerror("Error", "Title and valid Quantity are required.")
            return

        backend.add_book(title, author, category, int(quantity))
        messagebox.showinfo("Success", "Book added successfully.")
        self.populate_books()

    def delete_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a book to delete.")
            return
        book_id = self.tree.item(selected[0])['values'][0]
        backend.delete_book(book_id)
        messagebox.showinfo("Deleted", "Book deleted successfully.")
        self.populate_books()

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

        tk.Button(self.root, text="Add Book", command=self.add_book, bg="green", fg="white", font=("Arial", 12)).pack(pady=10)
        tk.Button(self.root, text="Delete Selected Book", command=self.delete_book, bg="red", fg="white", font=("Arial", 12)).pack(pady=5)
        
        self.populate_books()  

        self.tree = ttk.Treeview(self.root, columns=("ID", "Title", "Author", "Category", "Quantity"), show='headings')
        self.tree.heading("ID", text="ID")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Author", text="Author")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Quantity", text="Quantity")
        self.tree.pack(expand=True, fill="both", pady=20)

        self.populate_mock_data()

    def populate_mock_data(self):
        books = [
            (1, "1984", "George Orwell", "Fiction", 10),
            (2, "Sapiens", "Yuval Noah Harari", "History", 7),
            (3, "Python Basics", "John Doe", "Programming", 12),
        ]
        for book in books:
            self.tree.insert('', 'end', values=book)

    def mock_add_book(self):
        messagebox.showinfo("Mock", "Add Book clicked. (DB not connected)")

    def mock_delete_book(self):
        messagebox.showinfo("Mock", "Delete Book clicked. (DB not connected)")
