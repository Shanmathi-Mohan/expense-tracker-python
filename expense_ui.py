import tkinter as tk

expenses = []

def add_expense():
    item = item_entry.get()
    amount = amount_entry.get()

    if item and amount:
        expenses.append((item, float(amount)))
        listbox.insert(tk.END, f"{item} - ₹{amount}")
        item_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

def show_total():
    total = sum(amount for item, amount in expenses)
    total_label.config(text=f"Total: ₹{total}")

root = tk.Tk()
root.title("Expense Tracker")

tk.Label(root, text="Item").pack()
item_entry = tk.Entry(root)
item_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack()
tk.Button(root, text="Show Total", command=show_total).pack()

listbox = tk.Listbox(root)
listbox.pack()

total_label = tk.Label(root, text="Total: ₹0")
total_label.pack()

root.mainloop()