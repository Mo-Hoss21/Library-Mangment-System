from tkinter import *
from tkinter import messagebox

# ================= MAIN WINDOW =================
window = Tk()
window.title("Library Management System")
window.geometry("850x600")
window.config(bg="light gray")

# ================= GLOBAL VARIABLES =================
book_id = "B001"
book_details = ""
borrow_id = "BR001"
borrow_details = ""

# ================= FRAMES / SCREENS =================
main_frame = Frame(window, bg="light gray")
book_frame = Frame(window, bg="light gray")
book_add_frame = Frame(window, bg="light gray")
book_edit_frame = Frame(window, bg="light gray")

borrow_frame = Frame(window, bg="light gray")
borrow_add_frame = Frame(window, bg="light gray")
borrow_edit_frame = Frame(window, bg="light gray")
borrow_fee_frame = Frame(window, bg="light gray")

# Place all frames in the same location
main_frame.place(x=0, y=0, width=850, height=600)
book_frame.place(x=0, y=0, width=850, height=600)
book_add_frame.place(x=0, y=0, width=850, height=600)
book_edit_frame.place(x=0, y=0, width=850, height=600)

borrow_frame.place(x=0, y=0, width=850, height=600)
borrow_add_frame.place(x=0, y=0, width=850, height=600)
borrow_edit_frame.place(x=0, y=0, width=850, height=600)
borrow_fee_frame.place(x=0, y=0, width=850, height=600)


# ================= SCREEN FUNCTIONS =================
def show_main():
    main_frame.tkraise()


def show_book():
    book_frame.tkraise()


def show_book_add():
    book_add_frame.tkraise()


def show_book_edit():
    book_edit_frame.tkraise()


def show_borrow():
    borrow_frame.tkraise()


def show_borrow_add():
    borrow_add_frame.tkraise()


def show_borrow_edit():
    borrow_edit_frame.tkraise()


def show_borrow_fee():
    borrow_fee_frame.tkraise()


# ================= MAIN MENU SCREEN =================
Label(
    main_frame,
    text="LIBRARY MANAGEMENT SYSTEM",
    font=("Arial", 24, "bold"),
    bg="light gray"
).place(x=180, y=100)

Button(
    main_frame,
    text="Book Sub-system",
    width=35,
    height=2,
    command=show_book
).place(x=300, y=210)

Button(
    main_frame,
    text="Borrowed Book Sub-system",
    width=35,
    height=2,
    command=show_borrow
).place(x=300, y=280)

Button(
    main_frame,
    text="Exit System",
    width=25,
    height=2,
    command=window.destroy
).place(x=335, y=360)

# ================= BOOK SUB-SYSTEM SCREEN =================
Label(
    book_frame,
    text="Book Sub-system",
    font=("Arial", 24, "bold"),
    bg="light gray"
).place(x=290, y=50)

Button(
    book_frame,
    text="Add New Book",
    width=30,
    height=2,
    command=show_book_add
).place(x=315, y=130)

Button(
    book_frame,
    text="Display Book Details",
    width=30,
    height=2,
    command=lambda: display_book()
).place(x=315, y=190)

Button(
    book_frame,
    text="Edit Book ID",
    width=30,
    height=2,
    command=show_book_edit
).place(x=315, y=250)

Button(
    book_frame,
    text="Back to Main Menu",
    width=30,
    height=2,
    command=show_main
).place(x=315, y=310)

Button(
    book_frame,
    text="Exit",
    width=30,
    height=2,
    command=window.destroy
).place(x=315, y=370)

book_text = Text(book_frame, width=70, height=8)
book_text.place(x=140, y=450)


def display_book():
    if book_details == "":
        messagebox.showerror("Error", "No book details available.")
    else:
        book_text.delete("1.0", END)
        book_text.insert(END, book_details)


# ================= ADD BOOK SCREEN =================
Label(
    book_add_frame,
    text="Add New Book",
    font=("Arial", 22, "bold"),
    bg="light gray"
).place(x=320, y=30)

Label(book_add_frame, text="Book Title:", bg="light gray").place(x=220, y=100)
book_title_entry = Entry(book_add_frame, width=35)
book_title_entry.place(x=400, y=100)

Label(book_add_frame, text="Author Name:", bg="light gray").place(x=220, y=140)
book_author_entry = Entry(book_add_frame, width=35)
book_author_entry.place(x=400, y=140)

Label(book_add_frame, text="Publisher:", bg="light gray").place(x=220, y=180)
book_publisher_entry = Entry(book_add_frame, width=35)
book_publisher_entry.place(x=400, y=180)

Label(book_add_frame, text="Price:", bg="light gray").place(x=220, y=220)
book_price_entry = Entry(book_add_frame, width=35)
book_price_entry.place(x=400, y=220)

Label(book_add_frame, text="Year of Publication:", bg="light gray").place(x=220, y=260)
book_year_entry = Entry(book_add_frame, width=35)
book_year_entry.place(x=400, y=260)

Label(book_add_frame, text="Category:", bg="light gray").place(x=220, y=300)
book_category_entry = Entry(book_add_frame, width=35)
book_category_entry.place(x=400, y=300)


def add_book():
    global book_details

    title = book_title_entry.get()
    author = book_author_entry.get()
    publisher = book_publisher_entry.get()
    price = book_price_entry.get()
    year = book_year_entry.get()
    category = book_category_entry.get()

    if title == "" or author == "":
        messagebox.showerror(
            "Error",
            "Book title and author name are required."
        )
    else:
        book_details = (
                "Library Name: Central City Library\n"
                "Book ID: " + book_id + "\n"
                                        "Title: " + title + "\n"
                                                            "Author: " + author + "\n"
                                                                                  "Publisher: " + publisher + "\n"
                                                                                                              "Price: " + price + "\n"
                                                                                                                                  "Year of Publication: " + year + "\n"
                                                                                                                                                                   "Category: " + category + "\n"
        )

        book_text.delete("1.0", END)
        book_text.insert(END, book_details)

        messagebox.showinfo(
            "Success",
            "Book added successfully!"
        )
        show_book()
def clear_book_entries():
    book_title_entry.delete(0, END)
    book_author_entry.delete(0, END)
    book_publisher_entry.delete(0, END)
    book_price_entry.delete(0, END)
    book_year_entry.delete(0, END)
    book_category_entry.delete(0, END)


Button(book_add_frame, text="Submit", width=20, command=add_book).place(x=270, y=360)
Button(book_add_frame, text="Clear", width=20, command=clear_book_entries).place(x=450, y=360)
Button(book_add_frame, text="Back", width=20, command=show_book).place(x=360, y=410)

# ================= EDIT BOOK ID SCREEN =================
Label(
    book_edit_frame,
    text="Edit Book ID",
    font=("Arial", 22, "bold"),
    bg="light gray"
).place(x=330, y=80)

Label(book_edit_frame, text="Enter New Book ID:", bg="light gray").place(x=250, y=170)
new_book_id_entry = Entry(book_edit_frame, width=35)
new_book_id_entry.place(x=420, y=170)


def edit_book_id():
    global book_id, book_details

    new_id = new_book_id_entry.get()

    if new_id == "":
        messagebox.showerror("Error", "Please enter new book ID.")
    else:
        book_id = new_id
        if book_details != "":
            # Replace the old fixed ID format with the new one
            # Assuming the initial ID is always B001 or we find the exact line
            lines = book_details.split('\n')
            for i in range(len(lines)):
                if "Book ID:" in lines[i]:
                    lines[i] = "Book ID: " + book_id
            book_details = '\n'.join(lines)

            book_text.delete("1.0", END)
            book_text.insert(END, book_details)

        messagebox.showinfo("Success", "Book ID updated successfully!")
        show_book()


def clear_book_id():
    new_book_id_entry.delete(0, END)


Button(book_edit_frame, text="Submit", width=20, command=edit_book_id).place(x=280, y=230)
Button(book_edit_frame, text="Clear", width=20, command=clear_book_id).place(x=460, y=230)
Button(book_edit_frame, text="Back", width=20, command=show_book).place(x=370, y=290)

# ================= BORROWED BOOK SCREEN =================
Label(
    borrow_frame,
    text="Borrowed Book Sub-system",
    font=("Arial", 24, "bold"),
    bg="light gray"
).place(x=230, y=40)

Button(
    borrow_frame,
    text="Add New Borrowed Book",
    width=35,
    height=2,
    command=show_borrow_add
).place(x=290, y=110)

Button(
    borrow_frame,
    text="Display Borrowed Book Details",
    width=35,
    height=2,
    command=lambda: display_borrow()
).place(x=290, y=165)

Button(
    borrow_frame,
    text="Edit Borrowing Period",
    width=35,
    height=2,
    command=show_borrow_edit
).place(x=290, y=220)

Button(
    borrow_frame,
    text="Check Borrower and Book Details",
    width=35,
    height=2,
    command=lambda: display_borrow()
).place(x=290, y=275)

Button(
    borrow_frame,
    text="Compute Late Fees",
    width=35,
    height=2,
    command=show_borrow_fee
).place(x=290, y=330)

Button(
    borrow_frame,
    text="Back to Main Menu",
    width=35,
    height=2,
    command=show_main
).place(x=290, y=385)

Button(
    borrow_frame,
    text="Exit",
    width=35,
    height=2,
    command=window.destroy
).place(x=290, y=440)

borrow_text = Text(borrow_frame, width=75, height=6)
borrow_text.place(x=120, y=505)


def display_borrow():
    if borrow_details == "":
        messagebox.showerror("Error", "No borrowed book details available.")
    else:
        borrow_text.delete("1.0", END)
        borrow_text.insert(END, borrow_details)


# ================= ADD BORROWED BOOK SCREEN =================
Label(
    borrow_add_frame,
    text="Add New Borrowed Book",
    font=("Arial", 22, "bold"),
    bg="light gray"
).place(x=250, y=20)

Label(borrow_add_frame, text="Book Title:", bg="light gray").place(x=220, y=80)
br_title_entry = Entry(borrow_add_frame, width=35)
br_title_entry.place(x=430, y=80)

Label(borrow_add_frame, text="Author Name:", bg="light gray").place(x=220, y=115)
br_author_entry = Entry(borrow_add_frame, width=35)
br_author_entry.place(x=430, y=115)

Label(borrow_add_frame, text="Publisher:", bg="light gray").place(x=220, y=150)
br_publisher_entry = Entry(borrow_add_frame, width=35)
br_publisher_entry.place(x=430, y=150)

Label(borrow_add_frame, text="Borrower Name:", bg="light gray").place(x=220, y=185)
br_borrower_entry = Entry(borrow_add_frame, width=35)
br_borrower_entry.place(x=430, y=185)

Label(borrow_add_frame, text="Borrow Date:", bg="light gray").place(x=220, y=220)
br_bdate_entry = Entry(borrow_add_frame, width=35)
br_bdate_entry.place(x=430, y=220)

Label(borrow_add_frame, text="Return Date:", bg="light gray").place(x=220, y=255)
br_rdate_entry = Entry(borrow_add_frame, width=35)
br_rdate_entry.place(x=430, y=255)

Label(borrow_add_frame, text="Borrowing Period (Days):", bg="light gray").place(x=220, y=290)
br_period_entry = Entry(borrow_add_frame, width=35)
br_period_entry.place(x=430, y=290)

Label(borrow_add_frame, text="Overdue Days:", bg="light gray").place(x=220, y=325)
br_overdue_entry = Entry(borrow_add_frame, width=35)
br_overdue_entry.place(x=430, y=325)

Label(borrow_add_frame, text="Late Fee Per Day:", bg="light gray").place(x=220, y=360)
br_fee_entry = Entry(borrow_add_frame, width=35)
br_fee_entry.place(x=430, y=360)


def add_borrow():
    global borrow_details

    title = br_title_entry.get()
    author = br_author_entry.get()
    publisher = br_publisher_entry.get()
    borrower = br_borrower_entry.get()
    bdate = br_bdate_entry.get()
    rdate = br_rdate_entry.get()
    period = br_period_entry.get()
    overdue = br_overdue_entry.get()
    fee = br_fee_entry.get()

    if title == "" or borrower == "":
        messagebox.showerror("Error", "Book title and borrower name are required.")
    else:
        borrow_details = (
                "Record ID: " + borrow_id + "\n"
                                            "Book Title: " + title + " (Author: " + author + ")\n"
                                                                                             "Borrower: " + borrower + "\n"
                                                                                                                       "Borrow Date: " + bdate + "\n"
                                                                                                                                                 "Return Date: " + rdate + "\n"
                                                                                                                                                                           "Borrowing Period: " + period + " days\n"
                                                                                                                                                                                                           "Overdue Days: " + overdue + "\n"
                                                                                                                                                                                                                                        "Late Fee Per Day: " + fee + "\n"
        )
        borrow_text.delete("1.0", END)
        borrow_text.insert(END, borrow_details)
        messagebox.showinfo("Success", "Borrowed book added successfully!")
        show_borrow()


def clear_borrow_entries():
    br_title_entry.delete(0, END)
    br_author_entry.delete(0, END)
    br_publisher_entry.delete(0, END)
    br_borrower_entry.delete(0, END)
    br_bdate_entry.delete(0, END)
    br_rdate_entry.delete(0, END)
    br_period_entry.delete(0, END)
    br_overdue_entry.delete(0, END)
    br_fee_entry.delete(0, END)


Button(borrow_add_frame, text="Submit", width=20, command=add_borrow).place(x=270, y=420)
Button(borrow_add_frame, text="Clear", width=20, command=clear_borrow_entries).place(x=450, y=420)
Button(borrow_add_frame, text="Back", width=20, command=show_borrow).place(x=360, y=470)

# ================= EDIT BORROWING PERIOD SCREEN =================
Label(
    borrow_edit_frame,
    text="Edit Borrowing Period",
    font=("Arial", 22, "bold"),
    bg="light gray"
).place(x=280, y=90)

Label(borrow_edit_frame, text="Enter New Borrowing Period:", bg="light gray").place(x=230, y=180)
new_period_entry = Entry(borrow_edit_frame, width=35)
new_period_entry.place(x=420, y=180)


def edit_period():
    global borrow_details
    new_period = new_period_entry.get()

    if new_period == "":
        messagebox.showerror("Error", "Please enter new borrowing period.")
    else:
        borrow_details = borrow_details + "\nUpdated Borrowing Period: " + new_period + " days\n"
        borrow_text.delete("1.0", END)
        borrow_text.insert(END, borrow_details)
        messagebox.showinfo("Success", "Borrowing period updated successfully!")
        show_borrow()


def clear_new_period():
    new_period_entry.delete(0, END)


Button(borrow_edit_frame, text="Submit", width=20, command=edit_period).place(x=280, y=240)
Button(borrow_edit_frame, text="Clear", width=20, command=clear_new_period).place(x=460, y=240)
Button(borrow_edit_frame, text="Back", width=20, command=show_borrow).place(x=370, y=300)

# ================= COMPUTE LATE FEES SCREEN =================
Label(
    borrow_fee_frame,
    text="Compute Late Fees",
    font=("Arial", 22, "bold"),
    bg="light gray"
).place(x=290, y=90)

Label(borrow_fee_frame, text="Overdue Days:", bg="light gray").place(x=260, y=170)
overdue_entry = Entry(borrow_fee_frame, width=35)
overdue_entry.place(x=420, y=170)

Label(borrow_fee_frame, text="Late Fee Per Day:", bg="light gray").place(x=260, y=220)
fee_entry = Entry(borrow_fee_frame, width=35)
fee_entry.place(x=420, y=220)


def compute_fees():
    overdue = overdue_entry.get()
    fee = fee_entry.get()

    if overdue == "" or fee == "":
        messagebox.showerror("Error", "Please enter overdue days and late fee.")
    else:
        try:
            total = float(overdue) * float(fee)
            borrow_text.delete("1.0", END)
            borrow_text.insert(END, "Overdue Days: " + overdue + "\n")
            borrow_text.insert(END, "Late Fee Per Day: " + fee + "\n")
            borrow_text.insert(END, "Total Late Fees: " + str(total) + "\n")

            messagebox.showinfo("Result", "Total Late Fees = " + str(total))
            show_borrow()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values.")


def clear_fees():
    overdue_entry.delete(0, END)
    fee_entry.delete(0, END)


Button(borrow_fee_frame, text="Compute", width=20, command=compute_fees).place(x=280, y=280)
Button(borrow_fee_frame, text="Clear", width=20, command=clear_fees).place(x=460, y=280)
Button(borrow_fee_frame, text="Back", width=20, command=show_borrow).place(x=370, y=340)

# ================= START PROGRAM =================
show_main()
window.mainloop()