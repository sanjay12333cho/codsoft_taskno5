import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "contacts.json"


class ContactManager:

    def __init__(self, root):
        self.root = root
        self.root.title("Contact Manager")
        self.root.geometry("850x550")
        self.root.resizable(False, False)

        self.contacts = {}
        self.load_contacts()

        title = tk.Label(
            root,
            text="Contact Manager",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=10)

        form_frame = tk.Frame(root)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Name").grid(row=0, column=0, padx=5)
        self.name_entry = tk.Entry(form_frame, width=25)
        self.name_entry.grid(row=0, column=1, padx=5)

        tk.Label(form_frame, text="Phone").grid(row=0, column=2, padx=5)
        self.phone_entry = tk.Entry(form_frame, width=25)
        self.phone_entry.grid(row=0, column=3, padx=5)

        tk.Label(form_frame, text="Email").grid(row=0, column=4, padx=5)
        self.email_entry = tk.Entry(form_frame, width=25)
        self.email_entry.grid(row=0, column=5, padx=5)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Add",
            width=12,
            command=self.add_contact
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Update",
            width=12,
            command=self.update_contact
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Delete",
            width=12,
            command=self.delete_contact
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            width=12,
            command=self.clear_fields
        ).grid(row=0, column=3, padx=5)

        search_frame = tk.Frame(root)
        search_frame.pack(pady=10)

        tk.Label(search_frame, text="Search").pack(side=tk.LEFT)

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=5)

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_contact
        ).pack(side=tk.LEFT)

        columns = ("Name", "Phone", "Email")

        self.tree = ttk.Treeview(
            root,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=250)

        self.tree.pack(pady=10)

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_contact
        )

        self.counter_label = tk.Label(
            root,
            text=""
        )
        self.counter_label.pack()

        self.display_contacts()

    def load_contacts(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as file:
                    self.contacts = json.load(file)
            except:
                self.contacts = {}

    def save_contacts(self):
        with open(FILE_NAME, "w") as file:
            json.dump(
                self.contacts,
                file,
                indent=4
            )

    def add_contact(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()

        if not name or not phone:
            messagebox.showwarning(
                "Warning",
                "Name and Phone are required!"
            )
            return

        self.contacts[name] = {
            "phone": phone,
            "email": email
        }

        self.save_contacts()
        self.display_contacts()
        self.clear_fields()

    def update_contact(self):
        name = self.name_entry.get().strip()

        if name not in self.contacts:
            messagebox.showerror(
                "Error",
                "Contact not found!"
            )
            return

        self.contacts[name] = {
            "phone": self.phone_entry.get(),
            "email": self.email_entry.get()
        }

        self.save_contacts()
        self.display_contacts()

    def delete_contact(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select a contact first!"
            )
            return

        values = self.tree.item(
            selected[0]
        )["values"]

        name = values[0]

        if messagebox.askyesno(
            "Delete",
            f"Delete {name}?"
        ):
            del self.contacts[name]
            self.save_contacts()
            self.display_contacts()
            self.clear_fields()

    def search_contact(self):
        keyword = self.search_entry.get().lower()

        for item in self.tree.get_children():
            self.tree.delete(item)

        for name, info in self.contacts.items():
            if keyword in name.lower():
                self.tree.insert(
                    "",
                    tk.END,
                    values=(
                        name,
                        info["phone"],
                        info["email"]
                    )
                )

    def display_contacts(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for name, info in sorted(self.contacts.items()):
            self.tree.insert(
                "",
                tk.END,
                values=(
                    name,
                    info["phone"],
                    info["email"]
                )
            )

        self.counter_label.config(
            text=f"Total Contacts: {len(self.contacts)}"
        )

    def select_contact(self, event):
        selected = self.tree.selection()

        if selected:
            values = self.tree.item(
                selected[0]
            )["values"]

            self.clear_fields()

            self.name_entry.insert(
                0,
                values[0]
            )

            self.phone_entry.insert(
                0,
                values[1]
            )

            self.email_entry.insert(
                0,
                values[2]
            )

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)


root = tk.Tk()
app = ContactManager(root)
root.mainloop()