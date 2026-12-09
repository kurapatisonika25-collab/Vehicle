import tkinter as tk
from tkinter import ttk, messagebox

vehicles = []
services = []

root = tk.Tk()
root.title("Vehicle Service Management System")
root.geometry("1100x700")
root.configure(bg="#eef2f3")

title = tk.Label(root, text="🚗 VEHICLE SERVICE MANAGEMENT SYSTEM",
                 font=("Arial", 22, "bold"), bg="#263238", fg="white", pady=15)
title.pack(fill="x")

sidebar = tk.Frame(root, bg="#37474f", width=220)
sidebar.pack(side="left", fill="y")

content = tk.Frame(root, bg="#eef2f3")
content.pack(side="right", fill="both", expand=True)


def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


def dashboard():
    clear_content()

    tk.Label(content, text="Dashboard",
             font=("Arial", 22, "bold"), bg="#eef2f3").pack(pady=20)

    box = tk.Frame(content, bg="#eef2f3")
    box.pack(pady=20)

    cards = [
        ("Total Vehicles", len(vehicles)),
        ("Total Services", len(services)),
        ("Pending Services", sum(1 for s in services if s["status"] == "Pending")),
        ("Total Revenue", "₹" + str(sum(s["cost"] for s in services)))
    ]

    for i, (name, value) in enumerate(cards):
        f = tk.Frame(box, bg="white", width=180, height=110,
                     relief="solid", bd=1)
        f.grid(row=0, column=i, padx=10)
        f.pack_propagate(False)

        tk.Label(f, text=name, font=("Arial", 12, "bold"),
                 bg="white").pack(pady=15)
        tk.Label(f, text=value, font=("Arial", 18, "bold"),
                 bg="white").pack()

    tk.Label(content, text="Recent Services",
             font=("Arial", 16, "bold"), bg="#eef2f3").pack(pady=20)

    table = ttk.Treeview(content,
                         columns=("Vehicle", "Service", "Date", "Cost", "Status"),
                         show="headings")

    for col in ("Vehicle", "Service", "Date", "Cost", "Status"):
        table.heading(col, text=col)
        table.column(col, width=130)

    table.pack(fill="x", padx=30)

    for s in services[-8:]:
        table.insert("", "end",
                     values=(s["vehicle"], s["service"],
                             s["date"], "₹" + str(s["cost"]),
                             s["status"]))


def vehicle_page():
    clear_content()

    tk.Label(content, text="Vehicle Registration",
             font=("Arial", 22, "bold"), bg="#eef2f3").pack(pady=15)

    form = tk.Frame(content, bg="white", padx=20, pady=20)
    form.pack(padx=30, fill="x")

    labels = ["Vehicle Number", "Owner Name", "Phone",
              "Vehicle Model", "Vehicle Type", "Current KM"]

    entries = []

    for i, text in enumerate(labels):
        tk.Label(form, text=text, bg="white",
                 font=("Arial", 11)).grid(row=i//2, column=(i%2)*2,
                                          padx=10, pady=10, sticky="w")

        e = tk.Entry(form, width=25)
        e.grid(row=i//2, column=(i%2)*2+1, padx=10, pady=10)
        entries.append(e)

    def add_vehicle():
        try:
            data = {
                "number": entries[0].get(),
                "owner": entries[1].get(),
                "phone": entries[2].get(),
                "model": entries[3].get(),
                "type": entries[4].get(),
                "km": int(entries[5].get())
            }

            if not data["number"] or not data["owner"]:
                messagebox.showwarning("Warning", "Enter required details")
                return

            vehicles.append(data)
            messagebox.showinfo("Success", "Vehicle added successfully")

            for e in entries:
                e.delete(0, tk.END)

            display()

        except ValueError:
            messagebox.showerror("Error", "KM must be a number")

    def delete_vehicle():
        selected = table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a vehicle")
            return

        index = table.index(selected[0])
        vehicles.pop(index)
        display()

    tk.Button(form, text="Add Vehicle", command=add_vehicle,
              bg="#2e7d32", fg="white", width=15).grid(row=3, column=1, pady=15)

    tk.Button(form, text="Delete Vehicle", command=delete_vehicle,
              bg="#c62828", fg="white", width=15).grid(row=3, column=3)

    table = ttk.Treeview(content,
                         columns=("No", "Owner", "Phone", "Model", "Type", "KM"),
                         show="headings")

    for col in ("No", "Owner", "Phone", "Model", "Type", "KM"):
        table.heading(col, text=col)
        table.column(col, width=110)

    table.pack(fill="both", expand=True, padx=30, pady=20)

    def display():
        for item in table.get_children():
            table.delete(item)

        for v in vehicles:
            table.insert("", "end",
                         values=(v["number"], v["owner"], v["phone"],
                                 v["model"], v["type"], v["km"]))

    display()


def service_page():
    clear_content()

    tk.Label(content, text="Service Management",
             font=("Arial", 22, "bold"), bg="#eef2f3").pack(pady=15)

    form = tk.Frame(content, bg="white", padx=20, pady=20)
    form.pack(padx=30, fill="x")

    tk.Label(form, text="Vehicle Number", bg="white").grid(row=0, column=0, padx=10, pady=10)
    vehicle = tk.Entry(form, width=25)
    vehicle.grid(row=0, column=1, padx=10)

    tk.Label(form, text="Service Type", bg="white").grid(row=0, column=2, padx=10)

    service_type = ttk.Combobox(
        form,
        values=["General Service", "Oil Change", "Brake Service",
                "Engine Service", "Tyre Replacement", "Battery Service"],
        width=22
    )
    service_type.grid(row=0, column=3)

    tk.Label(form, text="Date", bg="white").grid(row=1, column=0, padx=10, pady=10)
    date = tk.Entry(form, width=25)
    date.grid(row=1, column=1)

    tk.Label(form, text="Mechanic", bg="white").grid(row=1, column=2)
    mechanic = tk.Entry(form, width=25)
    mechanic.grid(row=1, column=3)

    tk.Label(form, text="Cost", bg="white").grid(row=2, column=0, padx=10, pady=10)
    cost = tk.Entry(form, width=25)
    cost.grid(row=2, column=1)

    tk.Label(form, text="Status", bg="white").grid(row=2, column=2)

    status = ttk.Combobox(form,
                          values=["Pending", "Completed"],
                          width=22)
    status.grid(row=2, column=3)

    table = ttk.Treeview(content,
                         columns=("Vehicle", "Service", "Date",
                                  "Mechanic", "Cost", "Status"),
                         show="headings")

    for col in ("Vehicle", "Service", "Date", "Mechanic", "Cost", "Status"):
        table.heading(col, text=col)
        table.column(col, width=115)

    table.pack(fill="both", expand=True, padx=30, pady=20)

    def add_service():
        try:
            data = {
                "vehicle": vehicle.get(),
                "service": service_type.get(),
                "date": date.get(),
                "mechanic": mechanic.get(),
                "cost": float(cost.get()),
                "status": status.get()
            }

            if not data["vehicle"] or not data["service"]:
                messagebox.showwarning("Warning", "Enter service details")
                return

            services.append(data)

            messagebox.showinfo("Success", "Service added")

            vehicle.delete(0, tk.END)
            date.delete(0, tk.END)
            mechanic.delete(0, tk.END)
            cost.delete(0, tk.END)

            display()

        except ValueError:
            messagebox.showerror("Error", "Enter valid cost")

    def display():
        for item in table.get_children():
            table.delete(item)

        for s in services:
            table.insert("", "end",
                         values=(s["vehicle"], s["service"],
                                 s["date"], s["mechanic"],
                                 "₹" + str(s["cost"]),
                                 s["status"]))

    tk.Button(form, text="Add Service",
              command=add_service,
              bg="#1565c0", fg="white",
              width=15).grid(row=3, column=1, pady=10)

    display()


def bill_page():
    clear_content()

    tk.Label(content, text="Service Bill Calculator",
             font=("Arial", 22, "bold"), bg="#eef2f3").pack(pady=20)

    frame = tk.Frame(content, bg="white", padx=30, pady=30)
    frame.pack(padx=100, fill="x")

    fields = [
        "Oil Change",
        "Brake Service",
        "Engine Service",
        "Labour Charge",
        "Other Charges"
    ]

    entries = []

    for i, field in enumerate(fields):
        tk.Label(frame, text=field, bg="white",
                 font=("Arial", 11)).grid(row=i, column=0,
                                          padx=15, pady=10)

        e = tk.Entry(frame, width=25)
        e.grid(row=i, column=1, padx=15)
        entries.append(e)

    result = tk.Label(frame, text="Total: ₹0",
                      font=("Arial", 18, "bold"),
                      bg="white")
    result.grid(row=6, column=0, columnspan=2, pady=20)

    def calculate():
        try:
            total = sum(float(e.get() or 0) for e in entries)
            discount = total * 0.10 if total >= 10000 else 0
            final = total - discount

            result.config(
                text=f"Total: ₹{total:.2f}\n"
                     f"Discount: ₹{discount:.2f}\n"
                     f"Final Bill: ₹{final:.2f}"
            )

        except ValueError:
            messagebox.showerror("Error", "Enter valid amounts")

    tk.Button(frame, text="Calculate Bill",
              command=calculate,
              bg="#2e7d32", fg="white",
              width=18).grid(row=5, column=0, columnspan=2)


def due_page():
    clear_content()

    tk.Label(content, text="Service Due Checker",
             font=("Arial", 22, "bold"), bg="#eef2f3").pack(pady=30)

    frame = tk.Frame(content, bg="white", padx=40, pady=40)
    frame.pack(padx=150)

    tk.Label(frame, text="Last Service KM",
             bg="white").grid(row=0, column=0, padx=10, pady=15)

    last = tk.Entry(frame, width=25)
    last.grid(row=0, column=1)

    tk.Label(frame, text="Current KM",
             bg="white").grid(row=1, column=0, padx=10, pady=15)

    current = tk.Entry(frame, width=25)
    current.grid(row=1, column=1)

    result = tk.Label(frame, text="",
                      font=("Arial", 14, "bold"),
                      bg="white")
    result.grid(row=3, column=0, columnspan=2, pady=20)

    def check():
        try:
            l = int(last.get())
            c = int(current.get())

            difference = c - l

            if difference >= 5000:
                result.config(text="⚠ SERVICE DUE")
            elif difference >= 4000:
                result.config(text="⚠ SERVICE DUE SOON")
            else:
                result.config(text="✓ SERVICE NOT DUE")

        except ValueError:
            messagebox.showerror("Error", "Enter valid KM")

    tk.Button(frame, text="Check Service",
              command=check,
              bg="#1565c0", fg="white",
              width=18).grid(row=2, column=0,
                              columnspan=2, pady=10)


def exit_app():
    if messagebox.askyesno("Exit", "Do you want to exit?"):
        root.destroy()


buttons = [
    ("🏠 Dashboard", dashboard),
    ("🚘 Vehicles", vehicle_page),
    ("🔧 Services", service_page),
    ("💰 Billing", bill_page),
    ("⏰ Service Due", due_page),
    ("❌ Exit", exit_app)
]

for text, command in buttons:
    tk.Button(sidebar, text=text, command=command,
              font=("Arial", 12, "bold"),
              bg="#37474f", fg="white",
              activebackground="#546e7a",
              activeforeground="white",
              relief="flat",
              anchor="w",
              padx=20,
              pady=15).pack(fill="x")

dashboard()

root.mainloop()