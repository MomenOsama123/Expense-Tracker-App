import tkinter as tk 
from tkinter import messagebox,ttk 
import csv , os 

Expases_File="expenses.csv"

root = tk.Tk()  
root.title("Expense Tracker App") #Day 35
root.geometry("500x500")
root.configure(bg="#2c3e50")

expanse_list = []
category_var = tk.StringVar()


def load_expenses():    
    if os.path.exists(Expases_File):
        with open(Expases_File,newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                expanse_list.append(row)
                expanse_listbox.insert(tk.END, f"{row[0]} | ${row[1]}| {row[2]}")
                
def save_expense():
    with open(Expases_File,'w',newline='') as csvfile:
        writer = csv.writer(csvfile)
        for expanse in expanse_list:
            writer.writerow(expanse)
            
def add_expense():
    category = category_var.get()
    amount = amount_entry.get()          
    description = description_entry.get()
    if not amount.isdigit() or not category or not description:
        messagebox.showwarning("Input Error", "Please enter valid expense details.")
        return  
    
    expanse_list.append([category, amount, description ])
    expanse_listbox.insert(tk.END, f"{category} | ${amount} | {description}")
    calculate_total()
    clear_inputs()
    save_expense()
    
def delete_expense():
    selected = expanse_listbox.curselection()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select an expense to delete.")    
        return
    
    index=selected[0]
    del expanse_list[index]
    expanse_listbox.delete(index)
    calculate_total()
    save_expense()
    
def clear_inputs():
    category_var.set("Select Category")
    amount_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)    
  
def calculate_total():
    total = sum(int(expanse[1]) for expanse in expanse_list)
    total_label.config(text=f"Total Expenses: ${total:.2f}")   
     
def clear_all_expenses():
    if messagebox.askyesno("Confirm Clear", "Are you sure you want to clear all expenses?"):
        expanse_list.clear()
        expanse_listbox.delete(0, tk.END)
        calculate_total()
        save_expense()
        
title_lable =tk.Label(root, text="Expense Tracker", bg="#2c3e50", fg="white", font=("Helvetica", 24))
title_lable.pack(pady=10)

input_frame = tk.Frame(root, bg="#2c3e50")
input_frame.pack(pady=10)

category_label=tk.Label(input_frame, text="Category:", bg="#2c3e50", fg="white", font=("Helvetica", 12))
category_label.grid(row=0, column=0, padx=5, pady=5)
category_dropdown=ttk.Combobox(input_frame, textvariable=category_var, values=["Food", "Transport", "Entertainment", "Utilities", "Other"], font=("Helvetica", 12))
category_var.set("Select Category")
category_dropdown.grid(row=0, column=1, padx=5, pady=5)

amout_label=tk.Label(input_frame, text="Amount: ($)", bg="#2c3e50", fg="white", font=("Helvetica", 12))
amout_label.grid(row=1, column=0, padx=5, pady=5)
amount_entry=tk.Entry(input_frame, font=("Helvetica", 12))
amount_entry.grid(row=1, column=1, padx=5, pady=5)

description_label=tk.Label(input_frame, text="Description:", bg="#2c3e50", fg="white", font=("Helvetica", 12))
description_label.grid(row=2, column=0, padx=5, pady=5)
description_entry=tk.Entry(input_frame, font=("Helvetica", 12))
description_entry.grid(row=2, column=1, padx=5, pady=5)

btn_frame=tk.Frame(root, bg="#2c3e50")
btn_frame.pack(pady=10)


add_button=tk.Button(btn_frame, text="Add Expense", command=add_expense, bg="#28a745", fg="white", font=("Helvetica", 12))
add_button.grid(row=0, column=0, padx=5)  

del_button=tk.Button(btn_frame, text="Delete Expense", command=delete_expense, bg="#dc3545", fg="white", font=("Helvetica", 12))
del_button.grid(row=0, column=1, padx=5)  

clr_button=tk.Button(btn_frame, text="Clear All", command=clear_all_expenses, bg="#ffc107", fg="white", font=("Helvetica", 12))
clr_button.grid(row=0, column=2, padx=5)

frame= tk.Frame(root)
frame.pack(pady=10)

scrollbar=tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

expanse_listbox=tk.Listbox(frame, width=50, yscrollcommand=scrollbar.set, font=("Helvetica", 12))
expanse_listbox.pack()

scrollbar.config(command=expanse_listbox.yview)

total_label=tk.Label(root, text="Total Expenses: $0.00", bg="#2c3e50", fg="white", font=("Helvetica", 14))
total_label.pack(pady=10)

load_expenses()
calculate_total()

exit_button=tk.Button(root, text="Exit", command=root.quit, bg="#6c757d", fg="white", font=("Helvetica", 12))
exit_button.pack(pady=10)

root.mainloop()
