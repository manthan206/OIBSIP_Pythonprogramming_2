
import tkinter as tk
from tkinter import ttk, messagebox

from advanced.database import (
    initialize_database,
    add_user,
    get_users,
    save_record,
    get_history
)

from beginner.beginner_calculator import (
    calculate_bmi,
    classify_bmi
)


class BMICalculatorApp:

    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator")
        self.root.geometry("890x750")
        self.root.configure(bg="#f1f5f9")
        self.root.resizable(False, False)

        self.current_user_id = None

        self.setup_styles()
        self.create_widgets()
        self.load_users()

    def setup_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TEntry",
            padding=9,
            font=("Arial", 11)
        )

        style.configure(
            "TCombobox",
            padding=8,
            font=("Arial", 11)
        )

    def create_widgets(self):

        header = tk.Frame(
            self.root,
            bg="#1e3a8a",
            height=110
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="BMI CALCULATOR",
            font=("Arial", 25, "bold"),
            fg="white",
            bg="#1e3a8a"
        ).pack(pady=(20, 5))

        tk.Label(
            header,
            text="EdBytes Python Internship Project",
            font=("Arial", 11),
            fg="#dbeafe",
            bg="#1e3a8a"
        ).pack()

        card = tk.Frame(
            self.root,
            bg="white",
            padx=35,
            pady=25
        )
        card.pack(padx=55, pady=25, fill="both", expand=True)

        tk.Label(
            card,
            text="User Management",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(anchor="w")

        self.user_entry = ttk.Combobox(
            card,
            state="normal",
            font=("Arial", 11)
        )
        self.user_entry.pack(fill="x", pady=10)

        tk.Button(
            card,
            text="Select / Add User",
            command=self.select_user,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            pady=8
        ).pack(fill="x")

        tk.Label(
            card,
            text="Demonstration Inputs",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(anchor="w", pady=(20, 10))

        tk.Label(
            card,
            text="Weight (kg)",
            font=("Arial", 11),
            bg="white"
        ).pack(anchor="w")

        self.weight_entry = ttk.Entry(card)
        self.weight_entry.pack(fill="x", pady=7)

        tk.Label(
            card,
            text="Height (metres)",
            font=("Arial", 11),
            bg="white"
        ).pack(anchor="w")

        self.height_entry = ttk.Entry(card)
        self.height_entry.pack(fill="x", pady=7)

        tk.Button(
            card,
            text="CALCULATE & SAVE",
            command=self.calculate,
            bg="#0f766e",
            fg="white",
            font=("Arial", 12, "bold"),
            relief="flat",
            pady=11
        ).pack(fill="x", pady=15)

        self.result_label = tk.Label(
            card,
            text="Enter demonstration values",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#475569"
        )
        self.result_label.pack(pady=10)

        button_frame = tk.Frame(card, bg="white")
        button_frame.pack(fill="x", pady=10)

        tk.Button(
            button_frame,
            text="View Records",
            command=self.view_records,
            bg="#475569",
            fg="white",
            relief="flat",
            padx=12,
            pady=9
        ).pack(side="left", expand=True, fill="x", padx=4)

        tk.Button(
            button_frame,
            text="View Graph",
            command=self.view_graph,
            bg="#7c3aed",
            fg="white",
            relief="flat",
            padx=12,
            pady=9
        ).pack(side="left", expand=True, fill="x", padx=4)

        tk.Label(
            self.root,
            text="Educational demonstration only | Adult reference categories",
            font=("Arial", 9),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(pady=8)

    def load_users(self):

        try:
            users = get_users()

            self.user_entry["values"] = [
                user[1] for user in users
            ]

        except RuntimeError as error:
            messagebox.showerror("Database Error", str(error))

    def select_user(self):

        name = self.user_entry.get().strip()

        if not name:
            messagebox.showwarning(
                "Input Required",
                "Please enter a user name."
            )
            return

        try:
            self.current_user_id = add_user(name)
            self.user_entry.set(name)
            self.load_users()

            messagebox.showinfo(
                "Success",
                f"{name} selected successfully!"
            )

        except (ValueError, RuntimeError) as error:
            messagebox.showerror("Error", str(error))

    def calculate(self):

        if self.current_user_id is None:
            messagebox.showwarning(
                "User Required",
                "Please select a user first."
            )
            return

        try:
            weight = float(self.weight_entry.get())
            height = float(self.height_entry.get())

            bmi = calculate_bmi(weight, height)
            category = classify_bmi(bmi)

            colors = {
                "Underweight": "#d97706",
                "Normal": "#15803d",
                "Overweight": "#b45309",
                "Obese": "#b91c1c"
            }

            self.result_label.config(
                text=f"Demo BMI: {bmi:.2f}\nReference category: {category}",
                fg=colors[category]
            )

            save_record(
                self.current_user_id,
                weight,
                height,
                bmi,
                category
            )

            messagebox.showinfo(
                "Saved",
                "Record saved successfully!"
            )

        except ValueError as error:
            messagebox.showerror(
                "Invalid Input",
                f"Please enter valid positive numbers.\n{error}"
            )

        except RuntimeError as error:
            messagebox.showerror("Database Error", str(error))

    def view_records(self):

        if self.current_user_id is None:
            messagebox.showwarning(
                "User Required",
                "Select a user first."
            )
            return

        try:
            records = get_history(self.current_user_id)

            window = tk.Toplevel(self.root)
            window.title("Saved Records")
            window.geometry("700x350")

            columns = (
                "date", "weight", "height", "bmi", "category"
            )

            table = ttk.Treeview(
                window,
                columns=columns,
                show="headings"
            )

            headings = {
                "date": "Date",
                "weight": "Weight",
                "height": "Height",
                "bmi": "BMI",
                "category": "Category"
            }

            for column, heading in headings.items():
                table.heading(column, text=heading)

            table.pack(fill="both", expand=True)

            for record in records:
                _, weight, height, bmi, category, date = record

                table.insert(
                    "",
                    "end",
                    values=(
                        date,
                        weight,
                        height,
                        f"{bmi:.2f}",
                        category
                    )
                )

            if not records:
                messagebox.showinfo(
                    "History",
                    "No records available."
                )

        except RuntimeError as error:
            messagebox.showerror("Database Error", str(error))

    def view_graph(self):

        if self.current_user_id is None:
            messagebox.showwarning(
                "User Required",
                "Select a user first."
            )
            return

        try:
            records = get_history(self.current_user_id)

            if not records:
                messagebox.showinfo(
                    "History",
                    "No records available."
                )
                return

            from advanced.graph import show_graph

            show_graph(
                records,
                self.user_entry.get()
            )

        except (RuntimeError, ValueError) as error:
            messagebox.showerror("Error", str(error))


def start_application():

    try:
        initialize_database()

        root = tk.Tk()
        BMICalculatorApp(root)
        root.mainloop()

    except RuntimeError as error:
        messagebox.showerror("Startup Error", str(error))


if __name__ == "__main__":
    start_application()
