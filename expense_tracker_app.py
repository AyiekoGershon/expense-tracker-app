"""
Project 2: Expense Tracker App
A modern GUI application for tracking expenses using Python Tkinter.
"""

import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
from datetime import datetime


class ExpenseTrackerApp:
    """A modern Expense Tracker application with GUI."""

    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("700x750")
        self.root.minsize(600, 650)
        self.root.configure(bg="#0a0a1a")

        # Data storage
        self.expenses = []
        self.data_file = "expenses.json"

        # Color scheme
        self.colors = {
            "bg": "#0a0a1a",
            "secondary_bg": "#1a1a2e",
            "card_bg": "#16213e",
            "accent": "#00b4d8",
            "accent2": "#0077b6",
            "text": "#ffffff",
            "text_secondary": "#a0a0b0",
            "success": "#2ecc71",
            "warning": "#f39c12",
            "danger": "#e74c3c",
            "income": "#2ecc71",
            "expense": "#e74c3c",
            "hover": "#0f3460",
        }

        # Load saved expenses
        self.load_expenses()

        self.setup_ui()
        self.refresh_display()

    def setup_ui(self):
        """Set up the user interface."""
        # Main container
        self.main_frame = tk.Frame(self.root, bg=self.colors["bg"])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Header
        self.create_header()

        # Add expense section
        self.create_add_expense_section()

        # Summary section
        self.create_summary_section()

        # Expenses list section
        self.create_expenses_section()

        # Footer
        self.create_footer()

    def create_header(self):
        """Create the header section."""
        header_frame = tk.Frame(self.main_frame, bg=self.colors["bg"])
        header_frame.pack(fill=tk.X, pady=(0, 20))

        title_frame = tk.Frame(header_frame, bg=self.colors["bg"])
        title_frame.pack(side=tk.LEFT)

        tk.Label(
            title_frame,
            text="Expense Tracker",
            font=("Segoe UI", 24, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["text"],
        ).pack(anchor=tk.W)

        tk.Label(
            title_frame,
            text="Track your spending, save more money",
            font=("Segoe UI", 10),
            bg=self.colors["bg"],
            fg=self.colors["text_secondary"],
        ).pack(anchor=tk.W)

        # Total display
        total_frame = tk.Frame(header_frame, bg=self.colors["secondary_bg"])
        total_frame.pack(side=tk.RIGHT, padx=10)

        tk.Label(
            total_frame,
            text="Total Spent",
            font=("Segoe UI", 9),
            bg=self.colors["secondary_bg"],
            fg=self.colors["text_secondary"],
        ).pack(padx=15, pady=(8, 0))

        self.total_label = tk.Label(
            total_frame,
            text="$0.00",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors["secondary_bg"],
            fg=self.colors["accent"],
        )
        self.total_label.pack(padx=15, pady=(0, 8))

    def create_add_expense_section(self):
        """Create the add expense section."""
        add_frame = tk.Frame(self.main_frame, bg=self.colors["secondary_bg"])
        add_frame.pack(fill=tk.X, pady=(0, 15))

        inner_frame = tk.Frame(add_frame, bg=self.colors["secondary_bg"])
        inner_frame.pack(fill=tk.X, padx=15, pady=15)

        tk.Label(
            inner_frame,
            text="Add New Expense",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors["secondary_bg"],
            fg=self.colors["text"],
        ).pack(anchor=tk.W, pady=(0, 10))

        # Input row
        input_row = tk.Frame(inner_frame, bg=self.colors["secondary_bg"])
        input_row.pack(fill=tk.X)

        # Description
        desc_frame = tk.Frame(input_row, bg=self.colors["secondary_bg"])
        desc_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        tk.Label(
            desc_frame,
            text="Description",
            font=("Segoe UI", 9),
            bg=self.colors["secondary_bg"],
            fg=self.colors["text_secondary"],
        ).pack(anchor=tk.W)

        self.desc_entry = tk.Entry(
            desc_frame,
            font=("Segoe UI", 11),
            bg=self.colors["card_bg"],
            fg=self.colors["text"],
            insertbackground=self.colors["text"],
            relief=tk.FLAT,
            bd=0,
        )
        self.desc_entry.pack(fill=tk.X, ipady=2, padx=10, pady=8)

        # Amount
        amt_frame = tk.Frame(input_row, bg=self.colors["secondary_bg"])
        amt_frame.pack(side=tk.LEFT, padx=(0, 8))

        tk.Label(
            amt_frame,
            text="Amount ($)",
            font=("Segoe UI", 9),
            bg=self.colors["secondary_bg"],
            fg=self.colors["text_secondary"],
        ).pack(anchor=tk.W)

        self.amt_entry = tk.Entry(
            amt_frame,
            font=("Segoe UI", 11),
            bg=self.colors["card_bg"],
            fg=self.colors["text"],
            insertbackground=self.colors["text"],
            relief=tk.FLAT,
            bd=0,
            width=12,
        )
        self.amt_entry.pack(ipady=2, padx=10, pady=8)

        # Category
        cat_frame = tk.Frame(input_row, bg=self.colors["secondary_bg"])
        cat_frame.pack(side=tk.LEFT, padx=(0, 8))

        tk.Label(
            cat_frame,
            text="Category",
            font=("Segoe UI", 9),
            bg=self.colors["secondary_bg"],
            fg=self.colors["text_secondary"],
        ).pack(anchor=tk.W)

        self.category_var = tk.StringVar(value="Food")
        categories = ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health", "Education", "Other"]
        self.category_menu = ttk.Combobox(
            cat_frame,
            textvariable=self.category_var,
            values=categories,
            font=("Segoe UI", 10),
            state="readonly",
            width=12,
        )
        self.category_menu.pack(ipady=4)

        # Add button
        btn_frame = tk.Frame(input_row, bg=self.colors["secondary_bg"])
        btn_frame.pack(side=tk.LEFT, padx=(0, 0))

        tk.Label(
            btn_frame,
            text=" ",
            font=("Segoe UI", 9),
            bg=self.colors["secondary_bg"],
        ).pack(anchor=tk.W)

        add_btn = tk.Button(
            btn_frame,
            text="Add Expense",
            font=("Segoe UI", 10, "bold"),
            bg=self.colors["accent"],
            fg=self.colors["text"],
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2",
            activebackground=self.colors["accent2"],
            activeforeground=self.colors["text"],
            command=self.add_expense,
        )
        add_btn.pack()

        # Bind Enter key
        self.amt_entry.bind("<Return>", lambda e: self.add_expense())
        self.desc_entry.bind("<Return>", lambda e: self.amt_entry.focus())

    def create_summary_section(self):
        """Create the summary section."""
        summary_frame = tk.Frame(self.main_frame, bg=self.colors["secondary_bg"])
        summary_frame.pack(fill=tk.X, pady=(0, 15))

        inner_frame = tk.Frame(summary_frame, bg=self.colors["secondary_bg"])
        inner_frame.pack(fill=tk.X, padx=15, pady=12)

        tk.Label(
            inner_frame,
            text="Expense Summary",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors["secondary_bg"],
            fg=self.colors["text"],
        ).pack(anchor=tk.W, pady=(0, 8))

        # Summary stats
        stats_row = tk.Frame(inner_frame, bg=self.colors["secondary_bg"])
        stats_row.pack(fill=tk.X)

        # Total expenses
        stat1 = tk.Frame(stats_row, bg=self.colors["card_bg"])
        stat1.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8), ipady=8)

        tk.Label(
            stat1,
            text="Total Expenses",
            font=("Segoe UI", 9),
            bg=self.colors["card_bg"],
            fg=self.colors["text_secondary"],
        ).pack(pady=(8, 0))

        self.summary_total = tk.Label(
            stat1,
            text="$0.00",
            font=("Segoe UI", 16, "bold"),
            bg=self.colors["card_bg"],
            fg=self.colors["accent"],
        )
        self.summary_total.pack(pady=(0, 8))

        # Expense count
        stat2 = tk.Frame(stats_row, bg=self.colors["card_bg"])
        stat2.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=4, ipady=8)

        tk.Label(
            stat2,
            text="Number of Expenses",
            font=("Segoe UI", 9),
            bg=self.colors["card_bg"],
            fg=self.colors["text_secondary"],
        ).pack(pady=(8, 0))

        self.count_label = tk.Label(
            stat2,
            text="0",
            font=("Segoe UI", 16, "bold"),
            bg=self.colors["card_bg"],
            fg=self.colors["warning"],
        )
        self.count_label.pack(pady=(0, 8))

        # Average
        stat3 = tk.Frame(stats_row, bg=self.colors["card_bg"])
        stat3.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 0), ipady=8)

        tk.Label(
            stat3,
            text="Average Expense",
            font=("Segoe UI", 9),
            bg=self.colors["card_bg"],
            fg=self.colors["text_secondary"],
        ).pack(pady=(8, 0))

        self.avg_label = tk.Label(
            stat3,
            text="$0.00",
            font=("Segoe UI", 16, "bold"),
            bg=self.colors["card_bg"],
            fg=self.colors["success"],
        )
        self.avg_label.pack(pady=(0, 8))

    def create_expenses_section(self):
        """Create the expenses list section."""
        list_frame = tk.Frame(self.main_frame, bg=self.colors["bg"])
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))

        # Header row
        header_row = tk.Frame(list_frame, bg=self.colors["bg"])
        header_row.pack(fill=tk.X)

        tk.Label(
            header_row,
            text="Expense History",
            font=("Segoe UI", 14, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["text"],
        ).pack(side=tk.LEFT)

        # Action buttons
        action_frame = tk.Frame(header_row, bg=self.colors["bg"])
        action_frame.pack(side=tk.RIGHT)

        tk.Button(
            action_frame,
            text="Reset All",
            font=("Segoe UI", 9),
            bg=self.colors["danger"],
            fg=self.colors["text"],
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=4,
            cursor="hand2",
            activebackground="#c0392b",
            activeforeground=self.colors["text"],
            command=self.reset_expenses,
        ).pack(side=tk.LEFT, padx=(0, 5))

        tk.Button(
            action_frame,
            text="Export",
            font=("Segoe UI", 9),
            bg=self.colors["accent2"],
            fg=self.colors["text"],
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=4,
            cursor="hand2",
            activebackground=self.colors["accent"],
            activeforeground=self.colors["text"],
            command=self.export_expenses,
        ).pack(side=tk.LEFT)

        # Canvas and scrollbar
        canvas_frame = tk.Frame(list_frame, bg=self.colors["secondary_bg"])
        canvas_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        self.canvas = tk.Canvas(
            canvas_frame,
            bg=self.colors["secondary_bg"],
            highlightthickness=0,
            bd=0,
        )
        scrollbar = tk.Scrollbar(
            canvas_frame,
            orient=tk.VERTICAL,
            command=self.canvas.yview,
        )
        self.scrollable_frame = tk.Frame(self.canvas, bg=self.colors["secondary_bg"])

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=640)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def create_footer(self):
        """Create the footer section."""
        footer_frame = tk.Frame(self.main_frame, bg=self.colors["bg"])
        footer_frame.pack(fill=tk.X, pady=(5, 0))

        tk.Label(
            footer_frame,
            text="Expense Tracker App 2024 | Built with by DecodeLabs",
            font=("Segoe UI", 8),
            bg=self.colors["bg"],
            fg=self.colors["text_secondary"],
        ).pack()

    def _on_mousewheel(self, event):
        """Handle mousewheel scrolling."""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def add_expense(self):
        """Add a new expense."""
        description = self.desc_entry.get().strip()
        amount_str = self.amt_entry.get().strip()

        if not description:
            messagebox.showwarning("Warning", "Please enter a description!")
            return

        if not amount_str:
            messagebox.showwarning("Warning", "Please enter an amount!")
            return

        try:
            amount = float(amount_str)
            if amount <= 0:
                messagebox.showwarning("Warning", "Amount must be positive!")
                return
        except ValueError:
            messagebox.showwarning("Warning", "Please enter a valid number!")
            return

        expense = {
            "description": description,
            "amount": amount,
            "category": self.category_var.get(),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }

        self.expenses.append(expense)
        self.desc_entry.delete(0, tk.END)
        self.amt_entry.delete(0, tk.END)
        self.save_expenses()
        self.refresh_display()
        self.desc_entry.focus()

    def delete_expense(self, index):
        """Delete an expense."""
        if 0 <= index < len(self.expenses):
            if messagebox.askyesno("Confirm Delete", "Delete this expense?"):
                self.expenses.pop(index)
                self.save_expenses()
                self.refresh_display()

    def reset_expenses(self):
        """Reset all expenses."""
        if not self.expenses:
            messagebox.showinfo("Info", "No expenses to reset!")
            return
        if messagebox.askyesno("Confirm Reset", "Delete all expenses?"):
            self.expenses.clear()
            self.save_expenses()
            self.refresh_display()

    def export_expenses(self):
        """Export expenses to a text file."""
        if not self.expenses:
            messagebox.showinfo("Info", "No expenses to export!")
            return

        try:
            filename = f"expenses_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, "w") as f:
                f.write("=" * 50 + "\n")
                f.write("     EXPENSE REPORT\n")
                f.write(f"     Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
                f.write("=" * 50 + "\n\n")

                total = 0
                for i, exp in enumerate(self.expenses, 1):
                    f.write(f"{i}. {exp['description']}\n")
                    f.write(f"   Amount: ${exp['amount']:.2f}\n")
                    f.write(f"   Category: {exp['category']}\n")
                    f.write(f"   Date: {exp['date']}\n")
                    f.write("-" * 30 + "\n")
                    total += exp['amount']

                f.write(f"\nTotal Expenses: ${total:.2f}\n")
                f.write(f"Number of Expenses: {len(self.expenses)}\n")
                f.write(f"Average: ${total/len(self.expenses):.2f}\n")
                f.write("=" * 50 + "\n")

            messagebox.showinfo("Success", f"Expenses exported to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {e}")

    def refresh_display(self):
        """Refresh the expense display."""
        # Clear existing widgets
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # Update summary
        total = sum(exp["amount"] for exp in self.expenses)
        count = len(self.expenses)
        avg = total / count if count > 0 else 0

        self.total_label.configure(text=f"${total:.2f}")
        self.summary_total.configure(text=f"${total:.2f}")
        self.count_label.configure(text=str(count))
        self.avg_label.configure(text=f"${avg:.2f}")

        if not self.expenses:
            tk.Label(
                self.scrollable_frame,
                text="No expenses recorded yet!\nAdd your first expense to get started!",
                font=("Segoe UI", 14),
                bg=self.colors["secondary_bg"],
                fg=self.colors["text_secondary"],
                justify=tk.CENTER,
                pady=50,
            ).pack(fill=tk.BOTH, expand=True)
            return

        # Display expenses (newest first)
        for i, exp in enumerate(reversed(self.expenses)):
            actual_index = len(self.expenses) - 1 - i

            exp_frame = tk.Frame(
                self.scrollable_frame,
                bg=self.colors["card_bg"],
            )
            exp_frame.pack(fill=tk.X, pady=(0, 6), padx=10)

            # Category color indicator
            cat_colors = {
                "Food": "#e74c3c",
                "Transport": "#3498db",
                "Shopping": "#9b59b6",
                "Bills": "#e67e22",
                "Entertainment": "#f1c40f",
                "Health": "#2ecc71",
                "Education": "#1abc9c",
                "Other": "#95a5a6",
            }
            cat_color = cat_colors.get(exp["category"], "#95a5a6")
            cat_indicator = tk.Frame(exp_frame, bg=cat_color, width=4)
            cat_indicator.pack(side=tk.LEFT, fill=tk.Y)
            cat_indicator.pack_propagate(False)

            # Content
            content_frame = tk.Frame(exp_frame, bg=exp_frame["bg"])
            content_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=12, pady=8)

            # Description and amount
            top_row = tk.Frame(content_frame, bg=exp_frame["bg"])
            top_row.pack(fill=tk.X)

            tk.Label(
                top_row,
                text=exp["description"],
                font=("Segoe UI", 11, "bold"),
                bg=exp_frame["bg"],
                fg=self.colors["text"],
                anchor=tk.W,
            ).pack(side=tk.LEFT)

            tk.Label(
                top_row,
                text=f"${exp['amount']:.2f}",
                font=("Segoe UI", 11, "bold"),
                bg=exp_frame["bg"],
                fg=self.colors["accent"],
                anchor=tk.E,
            ).pack(side=tk.RIGHT)

            # Category and date
            bottom_row = tk.Frame(content_frame, bg=exp_frame["bg"])
            bottom_row.pack(fill=tk.X, pady=(4, 0))

            tk.Label(
                bottom_row,
                text=f"Category: {exp['category']}",
                font=("Segoe UI", 9),
                bg=exp_frame["bg"],
                fg=self.colors["text_secondary"],
            ).pack(side=tk.LEFT)

            tk.Label(
                bottom_row,
                text=exp["date"],
                font=("Segoe UI", 9),
                bg=exp_frame["bg"],
                fg=self.colors["text_secondary"],
            ).pack(side=tk.RIGHT)

            # Delete button
            del_btn = tk.Button(
                exp_frame,
                text="X",
                font=("Segoe UI", 10, "bold"),
                bg=exp_frame["bg"],
                fg=self.colors["danger"],
                relief=tk.FLAT,
                bd=0,
                cursor="hand2",
                activebackground=self.colors["hover"],
                activeforeground=self.colors["danger"],
                command=lambda idx=actual_index: self.delete_expense(idx),
            )
            del_btn.pack(side=tk.RIGHT, padx=(0, 10))

    def save_expenses(self):
        """Save expenses to JSON file."""
        try:
            with open(self.data_file, "w") as f:
                json.dump(self.expenses, f, indent=2)
        except Exception as e:
            print(f"Error saving expenses: {e}")

    def load_expenses(self):
        """Load expenses from JSON file."""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, "r") as f:
                    self.expenses = json.load(f)
        except Exception as e:
            print(f"Error loading expenses: {e}")
            self.expenses = []


def main():
    """Main entry point."""
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()