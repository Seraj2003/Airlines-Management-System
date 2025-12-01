import customtkinter as ctk
from tkinter import ttk, messagebox

# ------------------- SETTINGS --------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ------------------- MODERN TABLE UI --------------------
def create_modern_table(parent, columns):
    style = ttk.Style()
    style.theme_use("default")

    style.configure(
        "Modern.Treeview",
        background="#1e1e1e",
        foreground="white",
        fieldbackground="#1e1e1e",
        rowheight=32,
        bordercolor="#444",
        borderwidth=0,
        relief="flat"
    )

    style.configure(
        "Modern.Treeview.Heading",
        background="#333333",
        foreground="white",
        font=("Arial", 14, "bold"),
        relief="flat"
    )

    style.map(
        "Modern.Treeview",
        background=[("selected", "#0078ff")],
        foreground=[("selected", "#ffffff")]
    )

    table = ttk.Treeview(
        parent,
        columns=columns,
        show="headings",
        style="Modern.Treeview",
    )

    # scrollbars
    vsb = ttk.Scrollbar(parent, orient="vertical", command=table.yview)
    hsb = ttk.Scrollbar(parent, orient="horizontal", command=table.xview)
    table.configure(yscroll=vsb.set, xscroll=hsb.set)

    table.pack(fill="both", expand=True)
    vsb.pack(side="right", fill="y")
    hsb.pack(side="bottom", fill="x")

    for col in columns:
        table.heading(col, text=col.upper())
        table.column(col, width=150, anchor="center")

    return table


# ------------------- PASSENGER MANAGEMENT WINDOW --------------------
def open_booking_management():
    booking_win = ctk.CTkToplevel()
    booking_win.title("Booking Management")
    booking_win.geometry("500x400")

    title = ctk.CTkLabel(
        booking_win,
        text="Booking Management",
        font=("Arial", 24, "bold")
    )
    title.pack(pady=20)

    # Button Frame
    btn_frame = ctk.CTkFrame(booking_win)
    btn_frame.pack(pady=40)

    # Add Booking
    add_btn = ctk.CTkButton(
        btn_frame,
        text="Add Booking",
        width=250,
        height=50,
        font=("Arial", 16),
        command=open_add_booking_window
    )
    add_btn.pack(pady=10)

    # Cancel Booking
    cancel_btn = ctk.CTkButton(
        btn_frame,
        text="Cancel Booking",
        width=250,
        height=50,
        font=("Arial", 16),
        command=open_cancel_booking_window
    )
    cancel_btn.pack(pady=10)

    # Update Booking
    update_btn = ctk.CTkButton(
        btn_frame,
        text="Update Booking",
        width=250,
        height=50,
        font=("Arial", 16),
        command=open_update_booking_window
    )
    update_btn.pack(pady=10)


# --- Empty Functions (You will add code later) ---

def open_add_booking_window():
    win = ctk.CTkToplevel()
    win.title("Add Booking")
    win.geometry("400x300")
    ctk.CTkLabel(win, text="Add Booking Form Coming Soon", font=("Arial", 18)).pack(pady=20)

def open_cancel_booking_window():
    win = ctk.CTkToplevel()
    win.title("Cancel Booking")
    win.geometry("400x300")
    ctk.CTkLabel(win, text="Cancel Booking Window Coming Soon", font=("Arial", 18)).pack(pady=20)

def open_update_booking_window():
    win = ctk.CTkToplevel()
    win.title("Update Booking")
    win.geometry("400x300")
    ctk.CTkLabel(win, text="Update Booking Window Coming Soon", font=("Arial", 18)).pack(pady=20)

def open_passenger_window():
    pass_win = ctk.CTk()
    pass_win.title("Manage Passengers")
    pass_win.geometry("1100x600")

    header = ctk.CTkFrame(pass_win, corner_radius=0)
    header.pack(fill="x")

    ctk.CTkLabel(
        header,
        text="🧍 PASSENGER MANAGEMENT",
        font=("Arial", 28, "bold"),
        pady=20
    ).pack()

    # TABLE
    table_frame = ctk.CTkFrame(pass_win)
    table_frame.pack(fill="both", expand=True, padx=20, pady=20)

    columns = ("id", "name", "email", "phone", "passport", "flightno", "age")
    passenger_table = create_modern_table(table_frame, columns)

    # SAMPLE DATA
    sample_passengers = [
        (1, "Amit Kumar", "amit@gmail.com", "9123456789", "P12345", "AI-202", "27"),
        (2, "Riya Singh", "riya@gmail.com", "9876543210", "P55678", "AI-305", "31"),
        (3, "John Doe", "john@mail.com", "9001234567", "P11023", "AI-499", "29"),
    ]

    for p in sample_passengers:
        passenger_table.insert("", "end", values=p)

    # FORM
    form = ctk.CTkFrame(pass_win)
    form.pack(fill="x", padx=20, pady=10)

    entries = {}
    labels = ["Name", "Email", "Phone", "Passport", "Flight No", "Age"]

    for i, lbl in enumerate(labels):
        ctk.CTkLabel(form, text=lbl, font=("Arial", 15)).grid(row=0, column=i, padx=10)
        entry = ctk.CTkEntry(form, width=150)
        entry.grid(row=1, column=i, padx=10)
        entries[lbl] = entry

    # FUNCTIONS
    def add_passenger():
        data = [e.get() for e in entries.values()]
        if "" in data:
            messagebox.showerror("Error", "All fields required")
            return

        pid = len(passenger_table.get_children()) + 1
        passenger_table.insert("", "end", values=[pid] + data)
        messagebox.showinfo("Success", "Passenger Added")

        for e in entries.values():
            e.delete(0, "end")

    def delete_passenger():
        selected = passenger_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a passenger")
            return

        passenger_table.delete(selected)
        messagebox.showinfo("Deleted", "Passenger removed")

    def load_selected_passenger():
        selected = passenger_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a passenger")
            return

        values = passenger_table.item(selected)["values"]
        for i, key in enumerate(entries.keys()):
            entries[key].delete(0, "end")
            entries[key].insert(0, values[i + 1])

    def update_passenger():
        selected = passenger_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a passenger")
            return

        updated = [e.get() for e in entries.values()]
        pid = passenger_table.item(selected)["values"][0]

        passenger_table.item(selected, values=[pid] + updated)
        messagebox.showinfo("Updated", "Passenger updated")

    # BUTTONS
    btn_frame = ctk.CTkFrame(pass_win)
    btn_frame.pack(pady=10)

    ctk.CTkButton(btn_frame, text="➕ Add Passenger", width=160, command=add_passenger).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="✏ Edit Passenger", width=160, command=load_selected_passenger).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="💾 Save Update", width=160, command=update_passenger).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="❌ Delete Passenger", width=160, command=delete_passenger).pack(side="left", padx=10)

    pass_win.mainloop()


# ------------------- FLIGHT MANAGEMENT WINDOW --------------------
def open_flights_window():
    flight_win = ctk.CTk()
    flight_win.title("Manage Flights")
    flight_win.geometry("1100x600")

    header = ctk.CTkFrame(flight_win, corner_radius=0)
    header.pack(fill="x")

    ctk.CTkLabel(
        header,
        text="✈ FLIGHT MANAGEMENT",
        font=("Arial", 28, "bold"),
        pady=20
    ).pack()

    table_frame = ctk.CTkFrame(flight_win)
    table_frame.pack(fill="both", expand=True, padx=20, pady=20)

    columns = ("id", "flight_no", "source", "destination", "date", "time", "price")
    flight_table = create_modern_table(table_frame, columns)

    sample_flights = [
        (1, "AI-202", "Delhi", "Mumbai", "2025-12-10", "18:30", "5500"),
        (2, "AI-305", "Delhi", "Goa", "2025-12-12", "06:00", "6200"),
        (3, "AI-499", "Patna", "Bangalore", "2025-12-14", "21:20", "7200")
    ]

    for f in sample_flights:
        flight_table.insert("", "end", values=f)

    form = ctk.CTkFrame(flight_win)
    form.pack(fill="x", padx=20, pady=10)

    entries = {}
    labels = ["Flight No", "Source", "Destination", "Date (YYYY-MM-DD)", "Time (HH:MM)", "Price"]

    for i, lbl in enumerate(labels):
        ctk.CTkLabel(form, text=lbl, font=("Arial", 15)).grid(row=0, column=i, padx=10)
        entry = ctk.CTkEntry(form, width=150)
        entry.grid(row=1, column=i, padx=10)
        entries[lbl] = entry

    def add_flight():
        data = [e.get() for e in entries.values()]
        if "" in data:
            messagebox.showerror("Error", "All fields required")
            return

        flight_id = len(flight_table.get_children()) + 1
        flight_table.insert("", "end", values=[flight_id] + data)
        messagebox.showinfo("Success", "Flight Added")

        for e in entries.values():
            e.delete(0, "end")

    def delete_flight():
        selected = flight_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a flight")
            return

        flight_table.delete(selected)
        messagebox.showinfo("Deleted", "Flight removed")

    def load_selected_flight():
        selected = flight_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a flight")
            return

        values = flight_table.item(selected)["values"]
        for i, e in enumerate(entries.values()):
            e.delete(0, "end")
            e.insert(0, values[i + 1])

    def update_flight():
        selected = flight_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a flight")
            return

        updated = [e.get() for e in entries.values()]
        flight_id = flight_table.item(selected)["values"][0]

        flight_table.item(selected, values=[flight_id] + updated)
        messagebox.showinfo("Updated", "Flight updated successfully")

    btn_frame = ctk.CTkFrame(flight_win)
    btn_frame.pack(pady=10)

    ctk.CTkButton(btn_frame, text="➕ Add Flight", width=160, command=add_flight).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="✏ Edit Flight", width=160, command=load_selected_flight).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="💾 Save Update", width=160, command=update_flight).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="❌ Delete Flight", width=160, command=delete_flight).pack(side="left", padx=10)

    flight_win.mainloop()


# ------------------- BOOKING MANAGEMENT WINDOW --------------------
def open_booking_window():
    book_win = ctk.CTk()
    book_win.title("Booking Management")
    book_win.geometry("1100x600")

    header = ctk.CTkFrame(book_win, corner_radius=0)
    header.pack(fill="x")
    ctk.CTkLabel(header, text="🎟 BOOKING MANAGEMENT", font=("Arial", 28, "bold"), pady=20).pack()

    # Table
    table_frame = ctk.CTkFrame(book_win)
    table_frame.pack(fill="both", expand=True, padx=20, pady=20)

    columns = ("id", "passenger_id", "flight_id", "seat_no", "status")
    booking_table = create_modern_table(table_frame, columns)

    # SAMPLE DATA
    sample_bookings = [
        (1, "1", "AI-202", "12A", "Confirmed"),
        (2, "2", "AI-305", "05B", "Confirmed"),
        (3, "3", "AI-499", "20C", "Cancelled"),
    ]
    for b in sample_bookings:
        booking_table.insert("", "end", values=b)

    # Form
    form = ctk.CTkFrame(book_win)
    form.pack(fill="x", padx=20, pady=10)

    entries = {}
    labels = ["Booking ID", "Passenger ID", "Flight ID", "Seat No", "Status"]
    for i, lbl in enumerate(labels):
        ctk.CTkLabel(form, text=lbl, font=("Arial", 15)).grid(row=0, column=i, padx=10)
        entry = ctk.CTkEntry(form, width=150)
        entry.grid(row=1, column=i, padx=10)
        entries[lbl] = entry

    # Functions
    def add_booking():
        # booking id auto
        data = [entries[l].get() for l in labels[1:]]  # skip Booking ID
        if "" in data:
            messagebox.showerror("Error", "All fields required")
            return
        bid = len(booking_table.get_children()) + 1
        booking_table.insert("", "end", values=[bid] + data)
        messagebox.showinfo("Success", "Booking Added")
        for e in entries.values():
            e.delete(0, "end")

    def delete_booking():
        selected = booking_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a booking")
            return
        booking_table.delete(selected)
        messagebox.showinfo("Deleted", "Booking removed")

    def load_selected_booking():
        selected = booking_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a booking")
            return
        values = booking_table.item(selected)["values"]
        # fill entries (Booking ID is first)
        for i, key in enumerate(labels):
            entries[key].delete(0, "end")
            entries[key].insert(0, values[i])

    def update_booking():
        selected = booking_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a booking")
            return
        updated = [entries[l].get() for l in labels[1:]]  # skip Booking ID for values after id
        bid = booking_table.item(selected)["values"][0]
        booking_table.item(selected, values=[bid] + updated)
        messagebox.showinfo("Updated", "Booking updated")

    # Buttons
    btn_frame = ctk.CTkFrame(book_win)
    btn_frame.pack(pady=10)
    ctk.CTkButton(btn_frame, text="➕ Add Booking", width=160, command=add_booking).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="✏ Edit Booking", width=160, command=load_selected_booking).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="💾 Save Update", width=160, command=update_booking).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="❌ Delete Booking", width=160, command=delete_booking).pack(side="left", padx=10)

    # bind selection to auto-fill
    def on_select(event):
        selected = booking_table.selection()
        if not selected:
            return
        vals = booking_table.item(selected)["values"]
        for i, key in enumerate(labels):
            entries[key].delete(0, "end")
            entries[key].insert(0, vals[i])

    booking_table.bind("<<TreeviewSelect>>", on_select)

    book_win.mainloop()


# ------------------- HOME WINDOW --------------------
def open_home():
    home = ctk.CTk()
    home.title("Airline Management System - Admin Panel")
    home.geometry("900x550")

    header = ctk.CTkFrame(home, corner_radius=0)
    header.pack(fill="x")

    title = ctk.CTkLabel(
        header,
        text="✈ AIRLINE MANAGEMENT SYSTEM - ADMIN PANEL",
        font=("Arial", 26, "bold"),
        pady=20
    )
    title.pack()

    body = ctk.CTkFrame(home)
    body.pack(expand=True, fill="both", pady=20)

    left_frame = ctk.CTkFrame(body)
    left_frame.pack(side="left", fill="both", expand=True, padx=20, pady=20)

    logo_label = ctk.CTkLabel(
        left_frame,
        text="AIRLINE\nLOGO",
        font=("Arial", 32, "bold"),
        justify="center"
    )
    logo_label.place(relx=0.5, rely=0.5, anchor="center")

    right_frame = ctk.CTkFrame(body)
    right_frame.pack(side="right", fill="y", padx=20, pady=20)

    ctk.CTkLabel(
        right_frame,
        text="ADMIN MENU",
        font=("Arial", 22, "bold"),
        pady=15
    ).pack()

    ctk.CTkButton(
        right_frame, text="✈ Manage Flights", font=("Arial", 18), height=45,
        command=open_flights_window
    ).pack(pady=10, fill="x")

    ctk.CTkButton(
        right_frame, text="🧍 Manage Passengers", font=("Arial", 18), height=45,
        command=open_passenger_window
    ).pack(pady=10, fill="x")

    ctk.CTkButton(
        right_frame, text="🎟 Manage Bookings", font=("Arial", 18), height=45,
        command=open_booking_window
    ).pack(pady=10, fill="x")

    ctk.CTkButton(
        right_frame, text="⚙ Settings", font=("Arial", 18), height=45
    ).pack(pady=10, fill="x")

    home.mainloop()


# ------------------- LOGIN WINDOW --------------------
def login_window():
    login = ctk.CTk()
    login.title("Admin Login")
    login.geometry("400x300")

    ctk.CTkLabel(
        login,
        text="ADMIN LOGIN",
        font=("Arial", 24, "bold")
    ).pack(pady=20)

    ctk.CTkLabel(login, text="Username").pack()
    username = ctk.CTkEntry(login, width=260)
    username.pack(pady=5)

    ctk.CTkLabel(login, text="Password").pack()
    password = ctk.CTkEntry(login, width=260, show="*")
    password.pack(pady=5)

    def validate_login():
        if username.get() == "admin" and password.get() == "12345":
            messagebox.showinfo("Success", "Login Successful")
            login.destroy()
            open_home()
        else:
            messagebox.showerror("Error", "Invalid Username or Password")

    ctk.CTkButton(
        login, text="Login", height=40, command=validate_login
    ).pack(pady=25)

    login.mainloop()


# ------------------- START APP --------------------
login_window()
