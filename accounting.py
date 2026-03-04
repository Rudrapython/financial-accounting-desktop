import tkinter as tk
from tkinter import messagebox

from openpyxl import Workbook,load_workbook
import os

file_name="transaction.xlsx"

if not os.path.exists(file_name):
    wb=Workbook()
    sheet=wb.active
    sheet.append(["Type","amount","balance"])
    wb.save(file_name)

trancation=[]
balance=0

def add_income():
    global balance
    try:
        amount=float(amount_entry.get())
        balance+=amount
        trancation.append(f"income:+{amount}")
        update_balance()

        wb=load_workbook(file_name)
        sheet=wb.active
        sheet.append(["income",amount,balance])
        wb.save(file_name)

        amount_entry.delete(0,tk.END)
    except:
        messagebox.ERROR("enter valid amount")

def add_expense():
    global balance
    try:
        amount=float(amount_entry.get())
        balance-=amount
        trancation.append(f"income:-{amount}")
        update_balance()

        wb=load_workbook(file_name)
        sheet=wb.active
        sheet.append(["expense",amount,balance])
        wb.save(file_name)
        amount_entry.delete(0,tk.END)
    except:
        messagebox.ERROR("enter valid amount")


def update_balance():
    balance_label.config(text=f"current balance:Rs{balance}")

def show_transaction():
    history="\n".join(trancation)
    messagebox.showinfo("transation histroy",history if history else "no transations yet")   
root=tk.Tk()
root.title("finacial accounting app")
root.geometry("400x400")

main_frame=tk.Frame(root)
main_frame.place(relx=0.5, rely=0.15, anchor="n")
main_frame.pack(pady=100)

tk.Label(root,text="financial accounting system",font=("Arial",16)).pack(pady=5)



tk.Label(root,text="enter amount:").pack()
amount_entry=tk.Entry(root)
amount_entry.pack(pady=5)

tk.Button(root,text="add income",command=add_income,bg="green",fg="white").pack(pady=5)

tk.Button(root,text="add expense",command=add_expense,bg="red",fg="white").pack(pady=5)

balance_label=tk.Label(root,text="current balance:Rs 0",font=("Arial",12))
balance_label.pack(pady=10)

tk.Button(root,text="show transaction",command=show_transaction,bg="pink",fg="white").pack(pady=5)










root.mainloop()