import tkinter as tk
import customtkinter as c
import tkcalendar as tkc
import matplotlib.pyplot as plt
import numpy as n
import tkinter.font as font
import sqlite3
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from CTkMessagebox import CTkMessagebox
from tkinter import ttk
import csv

root = c.CTk()
h=root.winfo_screenheight()
w=root.winfo_screenwidth()
root.geometry(f"{h}x{w}")
root.title("Finance Tracker")
c.set_appearance_mode("system") # Modes: system (default), light, dark

table = ttk.Treeview

# ------------------ Export Button DATA BASE ------------------

import os

def get_db_path(filename):
    folder = os.path.join(os.environ["APPDATA"], "FinanceTracker")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, filename)


def export_to_csv():
   
    con = sqlite3.connect(get_db_path("mydatabase3.db"))
    cur = con.cursor()
    cur.execute(f"SELECT * FROM {newuser} ORDER BY id DESC") 
    CTkMessagebox(title="Success", message="Data exported to myfile.csv successfully!", icon="check", option_1="OK")
    rows = cur.fetchall()
    con.close()

    csvfile=get_db_path("myfile.csv")
    tx=["date, type, category, amount, description"]
    
    for y in tx:
        csvfile.write(y+",")
    csvfile.write("\n")

    for i in rows:
        for  t in i:
            csvfile.write(str(t)+",")
            print(t)
        csvfile.write("\n")        
    csvfile.close()


# ------------------ CREATE DATA BASE IF NOT EXISTS ------------------

def mydatabase3():

    con = sqlite3.connect(get_db_path("mydatabase3.db"))
    cur = con.cursor()
    cur.execute("""
         CREATE TABLE IF NOT EXISTS mydatabase3 (
            id INTEGER ,
            date TEXT,
            type TEXT,
            category TEXT,
            amount REAL,
            description TEXT
        )
    """)
    con.commit()
    con.close()

mydatabase3()

# ------------------Admin Button DATA BASE ------------------        

admin = "admin"
admin = admin.strip() 
adminpass = "admin123"
adminpass = adminpass.strip()  

def refresh_admin_table():
            
            global admin_table
            """Fetch all users from database and display in the table."""

            for row in admin_table.get_children():  
                admin_table.delete(row)
            
            con = sqlite3.connect(get_db_path("regdatabase.db"))
            cur = con.cursor()
            cur.execute("SELECT Fullname, Username, Email, Contactno FROM register")
            rows = cur.fetchall()
            for row in rows:
                admin_table.insert("", tk.END, values=row)
            con.close()

def del_row_from_regdatabase():

    selected_item = admin_table.selection()  

    if not selected_item:

        CTkMessagebox(title="Error", message="No user selected!", icon="warning")
        return  
    
    table_item = admin_table.item(selected_item)['values'][1]  
    admin_table.delete(selected_item)  

    con = sqlite3.connect(get_db_path("regdatabase.db"))
    cur = con.cursor()
    cur.execute("DELETE FROM register WHERE Username=?", (table_item,))
    CTkMessagebox(title="Success", message=f"User '{table_item}' deleted successfully!", icon="check")
    con.commit()
    con.close()

    refresh_admin_table()
 
def w2_deiconify():

    w2.deiconify()
    adminpage.destroy()

def admin_logoutfunction():

    logoutfunction()
    adminpage.destroy()    

def adminpanel():

    global adminpage, admin_table
    adminpage=c.CTkToplevel()
    adminpage.geometry(f"{h}x{w}")
    adminpage.title("Admin Panel")

    f4 = c.CTkFrame(master=adminpage, width=1700, height=800, fg_color="white")
    f4.place(relx=0.5, rely=0.5, anchor="center")

    Topframe=c.CTkFrame(master=f4, width=1700, height=70,fg_color="#13abc9")
    Topframe.place(x=800,y=0.5,anchor='n')

    logoutbtn=c.CTkButton(master=Topframe,width=130,height=40,text="Logout",corner_radius=8,font=('century gothic', 20, "bold"),fg_color="#070a87", command=admin_logoutfunction)
    logoutbtn.place(x=1600,rely=0.5 ,anchor='e')

    backbtn=c.CTkButton(master=Topframe,width=130,height=40,text="Back",corner_radius=8,font=('century gothic', 20, "bold"),fg_color="#7A0769", command=w2_deiconify)
    backbtn.place(x=1450,rely=0.5 ,anchor='e')

    admintitle=c.CTkLabel(master=Topframe,text="Welcome to Admin Panel",width=200, height=40,text_color="#031E60",font=('century gothic', 20, "bold"))
    admintitle.place(x=150,rely=0.5,anchor='w')

    admimframe=c.CTkFrame(master=f4, width=1500, height=600, fg_color="#6DE0D6")
    admimframe.place(relx=0.5,rely=0.5,anchor='center')
    
    adminlabel=c.CTkLabel(master=admimframe,text="Admin Panel - User Management",width=300, height=40,text_color="#031E60",font=('century gothic', 25, "bold"))
    adminlabel.place(relx=0.5,rely=0.1,anchor='center')

    deleteuser=c.CTkButton(master=admimframe,width=130,height=40,text="Delete User",corner_radius=8,font=('century gothic', 20, "bold"),fg_color="#C9223E", command=del_row_from_regdatabase)
    deleteuser.place(relx=0.91,rely=0.12,anchor='n')

    con = sqlite3.connect(get_db_path("regdatabase.db"))
    cur = con.cursor()
    cur.execute("SELECT Fullname, Username, Email, Contactno FROM register")    
    rows = cur.fetchall()
    con.close()

    style = ttk.Style()
    style.configure("Custom.Treeview", rowheight=30)
    style.configure("Treeview",font=("Arial", 14))  
    style.configure("Treeview.Heading",font=("Arial", 16, "bold")) 

    admin_table = ttk.Treeview(master=admimframe, height=15, columns=("Fullname", "Username", "Email", "Contactno"), show="headings", style="Custom.Treeview")

    admin_table.heading("Fullname", text="Full Name")
    admin_table.heading("Username", text="User Name")
    admin_table.heading("Email", text="Email ID")
    admin_table.heading("Contactno", text="Contact No")

    admin_table.column("Fullname", width=400,anchor='center')
    admin_table.column("Username", width=400,anchor='center')
    admin_table.column("Email", width=400,anchor='center')
    admin_table.column("Contactno", width=400,anchor='center')

    admin_table.place(relx=0.5, rely=0.50, relheight=0.6, anchor='center')

    for row in rows:
        admin_table.insert("", tk.END, values=row)

    scroll=ttk.Scrollbar(master=admimframe,orient=tk.VERTICAL,command=admin_table.yview)
    admin_table.configure(yscrollcommand=scroll.set)
    scroll.place(relx=0.95, rely=0.50, relheight=0.6, anchor="center")

    w2.withdraw()
    adminpage.deiconify()
    adminpage.mainloop()

# ------------------TABLE DATA BASE (Sub Frame 2 ) ------------------

def init_db(username):

    global newuser 

    newuser = username.strip() 
    if not newuser:
        print("No username provided!")
        return
    
    con = sqlite3.connect(get_db_path("mydatabase3.db"))
    cur = con.cursor()

    cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {newuser} (
            id INTEGER Primary Key AUTOINCREMENT,
            date TEXT,
            type TEXT,
            category TEXT,
            amount REAL,
            description TEXT
        )
    """)
    
    con.commit()
    con.close()

    print(f"Table '{newuser}' initialized successfully.")

# ------------------ SAVE DATA TO TABLE ------------------

def savedata():
   
    t = combo1.get()
    c1 = combo2.get()
    a = amount.get()
    d = description.get()
    dt = obj.get_date().strftime("%Y-%m-%d")  
    

    if t.strip() == " " or c1.strip() == " " or a.strip() == " ":
        CTkMessagebox(title="Error", message="All fields are required!", icon="cancel", option_1="OK")
        return
    
    try:
        a = float(a)  

    except ValueError:
        CTkMessagebox(title="Error", message="Amount must be a number!", icon="cancel", option_1="OK")
        return

    con = sqlite3.connect(get_db_path("mydatabase3.db"))
    cur = con.cursor()
    cur.execute(f"INSERT INTO {newuser} (date, type, category, amount, description) VALUES ( ?, ?, ?, ?, ?)", (dt, t, c1, a, d))
    con.commit()
    con.close()

    CTkMessagebox(title="Success", message="Transaction added successfully!", icon="check", option_1="OK")

    combo1.set(" ")
    combo2.set(" ")
    amount.delete(0, tk.END)
    description.delete(0, tk.END)
    obj.set_date(tkc.DateEntry().get_date())  
    refresh_table()

# ------------------ REFRESH TABLE FUNCTION ------------------

def refresh_table():
            
            global table
            """Fetch all {newuser} from database and display in the table."""

            con = sqlite3.connect(get_db_path("mydatabase3.db"))
            cur = con.cursor()
            cur.execute(f"SELECT * FROM {newuser} ORDER BY id DESC")
            rows = cur.fetchall()

            try:
                for row in table.get_children():
                    table.delete(row)
        
            except tk.TclError:
       
                return
            
            for row in rows:
                table.insert("", tk.END, values=row)

            con.close()

# ------------------ DELETE DATA FROM TABLE ------------------ 

def delrow():

    selected_item = table.selection()

    if not selected_item:
        CTkMessagebox(title="Error", message="Please select a record to delete!", icon="warning")
        return

    # Ask user for confirmation before deleting
    msg = CTkMessagebox(title="Confirm Delete",message="Are you sure you want to delete this record?",icon="warning",option_1="Yes",option_2="No")
    response = msg.get()

    if response == "Yes":
        table_item = table.item(selected_item)['values'][0]  # ID column
        table.delete(selected_item)

        con = sqlite3.connect(get_db_path("mydatabase3.db"))
        cur = con.cursor()
        cur.execute(f"DELETE FROM {newuser} WHERE id=?", (table_item,))
        con.commit()
        con.close()

        CTkMessagebox(title="Deleted", message="Record deleted successfully!", icon="check")
        refresh_table()

    else:
        CTkMessagebox(title="Cancelled", message="Deletion cancelled.", icon="info")

# ------------------ CALLING TWO FUNCTIONS ------------------

def del_shw_chart():
     
     delrow()
     refresh_table()
     show_expense_chart()
     show_values()
     
def fetchdata():
        
         savedata()
         refresh_table()    
         show_expense_chart()
         show_values()

    # ------------------ REGISTER DATABASE (REGISTER FRAME (regester information frame)) ------------------

def regdb():
    
    con = sqlite3.connect(get_db_path("regdatabase.db"))
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS register (
            Fullname TEXT,
            Username TEXT,
            Email TEXT,
            Contactno REAL,
            Password TEXT
        )
    """)
    con.commit()
    con.close()

def reg_save():

    fn=user1.get()
    un=user2.get()
    em=user3.get()
    cn=user4.get()
    pa=user5.get()

    if fn.strip()=="" or un.strip()=="" or em.strip()=="" or cn.strip()=="" or pa.strip()=="":
        return

    con=sqlite3.connect(get_db_path("regdatabase.db"))
    cur=con.cursor()
    cur.execute("INSERT INTO register (Fullname,Username,Email,Contactno,Password) VALUES (?,?,?,?,?)",(fn,un,em,cn,pa))
    con.commit()
    con.close()

    print("Registration Successful!")
    print(fn,un,em,cn,pa)

# ------------------ Show Message Box Function ------------------

def msg_box():
   
    if user1.get()=="" or user2.get()=="" or user3.get()=="" or user4.get()=="" or user5.get()=="":
        CTkMessagebox(title="Error",message="All fields are required!",icon="cancel",option_1="OK")

    else:   
       
        w1.destroy() 
        CTkMessagebox(title="Success",message="Registration Successful!",icon="check",option_1="OK")
        root.deiconify()

# ------------------ Login Function ------------------

def login():

    username = user.get().strip()
    password = pas.get().strip()

    print("Login attempt:", username, password)

    # ✅ ADMIN LOGIN (independent of DB)
    if username == admin and password == adminpass:
        print("Admin login successful!")
        init_db(username)
        loginpage()
        return

    # ✅ USER LOGIN FROM DATABASE
    con = sqlite3.connect(get_db_path("regdatabase.db"))
    cur = con.cursor()
    cur.execute("SELECT * FROM register WHERE Username=? AND Password=?", (username, password))
    result = cur.fetchone()
    con.close()

    if result:
        print("User login successful!")
        init_db(username)
        loginpage()
    else:
        CTkMessagebox(title="Error", message="Invalid username or password!", icon="cancel")


# ------------------ LogOut Function  ------------------

def logoutfunction():

    global w2
    w2.destroy()
    pas.delete(0,"end")
    user.delete(0,"end")
 
    root.deiconify()            

# ------------------ REGISTER FRAME (regester information frame) ------------------

def reg():

    global user1, user2, user3, user4, user5, w1,newuser

    root.withdraw()
    w1=c.CTkToplevel()
    w1.geometry(f"{h}x{w}")
    w1.title("Register !")

    f2 = c.CTkFrame(master=w1,width=450, height=500, corner_radius=25, bg_color="transparent",fg_color="white")
    f2.place(relx=0.5,rely=0.5,anchor="center")

    label1 = c.CTkLabel(master=f2, text="Full Name:", font=('century gothic', 20, "bold"), text_color="black")
    label1.place(x=55, y=50)
   
    label2 = c.CTkLabel(master=f2, text="User Name:", font=('century gothic', 20, "bold"), text_color="black")
    label2.place(x=45, y=120)

    label3 = c.CTkLabel(master=f2, text="Email ID:", font=('century gothic', 20, "bold"), text_color="black")
    label3.place(x=73, y=190)

    label4 = c.CTkLabel(master=f2,text="Contact No:", font=('century gothic', 20, "bold"), text_color="black")
    label4.place(x=45, y=260)

    label5 = c.CTkLabel(master=f2, text="Password:", font=('century gothic', 20, "bold"), text_color="black")
    label5.place(x=65, y=330)

    user1 = c.CTkEntry(master=f2,placeholder_text="Enter Full Name..", font=('century gothic', 14, "bold"),fg_color="white", text_color="black", width=220, height=40, corner_radius=8)    
    user1.place(x=175, y=48)

    user2 = c.CTkEntry(master=f2,placeholder_text="Enter User Name ..", font=('century gothic', 14, "bold"),fg_color="white", text_color="black", width=220, height=40, corner_radius=8)    
    user2.place(x=175, y=118)
  
    user3 = c.CTkEntry(master=f2,placeholder_text="Enter Email ID..", font=('century gothic', 14, "bold"),fg_color="white", text_color="black", width=220, height=40, corner_radius=8)    
    user3.place(x=175, y=188)

    user4 = c.CTkEntry(master=f2,placeholder_text="Enter Contact No..", font=('century gothic', 14, "bold"),fg_color="white", text_color="black", width=220, height=40, corner_radius=8)    
    user4.place(x=175, y=258)

    user5= c.CTkEntry(master=f2,placeholder_text="Enter Password..", font=('century gothic', 14, "bold"),fg_color="white", text_color="black", width=220, height=40, corner_radius=8)    
    user5.place(x=175, y=328)

    rb2= c.CTkButton(master=f2, width=100, height=40, text="Register",font=('century gothic', 15, "bold"),fg_color="blue",hover_color="light gray", corner_radius=8,command=lambda:([reg_save(),msg_box()]))
    rb2.place(relx=0.4, y=430,anchor="e")

    backbtn=c.CTkButton(master=f2,text="Back",width=100,height=40,corner_radius=8,font=('century gothic', 15, "bold"),fg_color="#070a87", command=lambda:[w1.destroy(),root.deiconify()])
    backbtn.place(relx=0.6,y=430,anchor='w')

# ------------------ LOGIN FRAME( all pages inside this frame ) ------------------

income_categories = ["Salary", "Bonus", "Other"]
expense_categories = ["Food", "Transport", "Housing", "Entertainment","Utilities", "Healthcare", "Education", "Other"]

def update_categories(choice):

    if choice == "Income":
        combo2.configure(values=income_categories)
        combo2.set(" ") 

    elif choice == "Expense":
        combo2.configure(values=expense_categories)
        combo2.set(" ")  

    else:
        combo2.configure(values=[" "])  
        combo2.set(" ")

def loginpage():

    global w2
    global total_income, total_expense, balance,Topframe

    root.withdraw()  
    w2 = c.CTkToplevel()
    w2.geometry(f"{h}x{w}")
    w2.title("Dashboard")
    
    f3 = c.CTkFrame(master=w2, width=1700, height=800, fg_color="white")
    f3.place(relx=0.5, rely=0.5, anchor="center")

    Topframe=c.CTkFrame(master=f3, width=1700, height=70,fg_color="#13abc9")
    Topframe.place(x=800,y=0.5,anchor='n')

    if newuser ==admin:

        adminbutton= c.CTkButton(master=Topframe, width=130, height=40, text="Admin",corner_radius=8,font=('century gothic',20, "bold"),fg_color="red", hover_color="light gray", command=adminpanel)
        adminbutton.place(x=1450,rely=0.5 ,anchor='e')

    logoutbtn=c.CTkButton(master=Topframe,width=130,height=40,text="Logout",corner_radius=8,font=('century gothic', 20, "bold"),fg_color="#070a87", command=logoutfunction)
    logoutbtn.place(x=1600,rely=0.5 ,anchor='e')

    welleb=c.CTkLabel(master=Topframe,text="WELCOME",width=200, height=40,text_color="#0c3db7",font=('century gothic', 20, "bold"))
    welleb.place(x=130,rely=0.5,anchor='w')

     # ------------------ ADD TRANSACTION (SUB FRAME 1) ------------------

    global entrydate, entrycombo1, entrycombo2, entryamount, entrydescription
    global combo1, combo2, amount, description, obj, table

    frame1=c.CTkFrame(master=f3, width=500, height=340,  fg_color="#fee9c2")
    frame1.place(x=600,rely=0.33,anchor='e')

    thead=c.CTkLabel(master=frame1,text="ADD TRANSACTION",width=200, height=40,text_color="#0c3db7",font=('century gothic', 20, "bold"))
    thead.place(relx=0.5,rely=0.015,anchor='n')

    typ=c.CTkLabel(master=frame1,text="Type :",width=100, height=40,font=('century gothic', 15, "bold"),text_color="#031647")
    typ.place(relx=0.13,rely=0.30,anchor='w')

    combo1=c.CTkComboBox(master=frame1,values=[" ","Income","Expense"], font=('century gothic', 15, "bold"),corner_radius=5,command=update_categories)
    combo1.place(relx=0.30,rely=0.30,anchor='w')
  
    cat=c.CTkLabel(master=frame1,text="Category :",width=100, height=40,font=('century gothic', 15, "bold"),text_color="#031647")
    cat.place(relx=0.1,rely=0.40,anchor='w')

    combo2=c.CTkComboBox(master=frame1,values=[" "],font=('century gothic', 15, "bold"),corner_radius=5)
    combo2.place(relx=0.30,rely=0.40,anchor='w')
   
    amou=c.CTkLabel(master=frame1,text="Amount(RS) :",width=100, height=40,font=('century gothic', 15, "bold"),text_color="#031647")
    amou.place(relx=0.08,rely=0.50,anchor='w')

    amount= c.CTkEntry(master=frame1,width=150, height=15, placeholder_text="Enter Amount...",font=('century gothic', 14, "bold"), corner_radius=5)
    amount.place(relx=0.30, rely=0.50,anchor='w')

    desc=c.CTkLabel(master=frame1,text="Description :",width=100, height=40,font=('century gothic', 15, "bold"),text_color="#031647")
    desc.place(relx=0.08,rely=0.60,anchor='w')

    description= c.CTkEntry(master=frame1,width=150, height=15, placeholder_text="Description.",font=('century gothic', 14, "bold"), corner_radius=5)
    description.place(relx=0.30, rely=0.60,anchor='w')
   
    date=c.CTkLabel(master=frame1,text="Date :",width=100, height=40,font=('century gothic', 15, "bold"),text_color="#031647")
    date.place(relx=0.13,rely=0.70,anchor='w')

    obj=tkc.DateEntry(master=frame1,width=20, height=40,font=('century gothic', 15, "bold"))      
    obj.place(relx=0.30,rely=0.70,anchor='w')
   
    addbtn = c.CTkButton(master=frame1, text="Add Transaction", width=130, height=40, corner_radius=8,font=('century gothic', 20, "bold"),fg_color="#072787", command=fetchdata)
    addbtn.place(relx=0.5,rely=0.90,anchor='center')

    # ------------------ TABLE FRAME (SUB FRAME 2) ------------------]

    global table

    frame2=c.CTkFrame(master=f3, width=990, height=340, fg_color="#95e3ea")
    frame2.place(x=1100,rely=0.33,anchor='center')

    rec=c.CTkLabel(master=frame2,text="RECENT TRANSACTION",width=200, height=40,text_color="#0c3db7",font=('century gothic', 20, "bold"))
    rec.place(relx=0.5,rely=0.015,anchor='n')

    delbtn = c.CTkButton(master=frame2, text="Delete ", width=100, height=40,corner_radius=8,font=('century gothic', 20, "bold"), fg_color="#072787",command= del_shw_chart)
    delbtn.place(relx=0.93,rely=0.30,anchor='center')

    expbtn = c.CTkButton(master=frame2, text="Export", width=100, height=40,corner_radius=8,font=('century gothic', 20, "bold"), fg_color="#5F0352",command= export_to_csv)
    expbtn.place(relx=0.93,rely=0.50,anchor='center')

    style = ttk.Style()
    style.configure("Custom.Treeview",font=("Arial", 14),rowheight=35)             
    style.configure("Custom.Treeview.Heading",font=("Arial", 15, "bold")) 

    table = ttk.Treeview(frame2,height=15, columns=("ID", "Date", "Type", "Category", "Amount", "Description") ,show="headings", style="Custom.Treeview")
    
    table.heading("ID", text="ID")
    table.heading("Date", text="Date")
    table.heading("Type", text="Type")
    table.heading("Category", text="Category")
    table.heading("Amount", text="Amount (Rs)")
    table.heading("Description", text="Description")

    table.column("ID", width=70)
    table.column("Date", width=160)
    table.column("Type", width=160)
    table.column("Category", width=160)
    table.column("Amount", width=160)
    table.column("Description", width=300)

    table.place(relx=0.42,rely=0.20,anchor='n', relheight=0.75)

    scroll=ttk.Scrollbar(master=frame2,orient=tk.VERTICAL,command=table.yview)
    table.configure(yscrollcommand=scroll.set)
    scroll.place(relx=0.85, rely=0.20, relheight=0.75, anchor='n')

    refresh_table()

    # ------------------ FINANCIAL SUMMARY (SUB FRAME 3) ------------------

    global frame3
    global tinco2, texp2, bala2
    
    total_income = 0
    total_expense = 0
    balance = 0
    
    frame3=c.CTkFrame(master=f3, width=500, height=340,  fg_color="#a374e5")
    frame3.place(x=600,rely=0.77,anchor='e')

    thead=c.CTkLabel(master=frame3,text="FINANCIAL SUMMARY",width=200, height=40,text_color="#0c3db7",font=('century gothic', 20, "bold"))
    thead.place(relx=0.5,rely=0.015,anchor='n')

    tinco=c.CTkLabel(master=frame3,text="Total Income :",width=100, height=40,font=('century gothic', 15, "bold"))
    tinco.place(relx=0.095,rely=0.30,anchor='w')

    tinco2=c.CTkLabel(master=frame3,text=total_income ,width=100, height=40,font=('century gothic', 15, "bold"),text_color="white")
    tinco2.place(relx=0.350,rely=0.30,anchor='w')

    texp=c.CTkLabel(master=frame3,text="Total Expenses :",width=100, height=40,font=('century gothic', 15, "bold"))
    texp.place(relx=0.07,rely=0.40,anchor='w')

    texp2=c.CTkLabel(master=frame3,text=total_expense, width=100, height=40,font=('century gothic', 15, "bold"),text_color="white")
    texp2.place(relx=0.350,rely=0.40,anchor='w')

    bala=c.CTkLabel(master=frame3,text="Balance :",width=100, height=40,font=('century gothic', 15, "bold"))
    bala.place(relx=0.13,rely=0.50,anchor='w')

    bala2=c.CTkLabel(master=frame3,text=balance, width=100, height=40,font=('century gothic', 15, "bold"),text_color="white")
    bala2.place(relx=0.350,rely=0.50,anchor='w')

    show_values()

    # ------------------ CHART FRAME (SUB FRAME 4) ------------------ 

    global frame4

    frame4=c.CTkFrame(master=f3, width=990, height=340, fg_color="#51c78a")
    frame4.place(x=1100,rely=0.77,anchor='center')

    exana=c.CTkLabel(master=frame4,text="EXPENSES ANALYSIS",width=200, height=40,text_color="#0c3db7",font=('century gothic', 20, "bold"))
    exana.place(relx=0.5,rely=0.015,anchor='n')

    show_expense_chart()

# ------------------ EXPENSE CHART FUNCTION(sub frame 4 database) ------------------

def show_expense_chart():
    
    for widget in frame4.winfo_children():
        widget.destroy()

    con = sqlite3.connect(get_db_path("mydatabase3.db"))
    cur = con.cursor()
    cur.execute(f"SELECT category, SUM(amount) FROM {newuser} WHERE type='Expense' GROUP BY category")
    rows = cur.fetchall()
    con.close()

    if not rows:
        return 

    categories = [row[0] for row in rows]
    values = [row[1] for row in rows]

    fig, ax = plt.subplots(figsize=(12,3.3))
    ax.bar(categories, values, color=["#FDE2E4", "#E2F0CB", "#CDE7F0", "#FFF1C9", "#F6E6F7", "#D9F2F1", "#FFE5B4", "#E9F5DB"])


    ax.set_ylabel("Amount (Rs)")
    ax.set_title("Expenses by Category")
    ax.set_xticks(range(len(categories))) 
    ax.set_xticklabels(categories, rotation=30, ha="right")

    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=frame4)
    canvas.draw()
    canvas.get_tk_widget().place(relx=0.5, rely=0.55, anchor='center')

# ------------------- SHOW VALUE(Sub frame 3 data base) ------------------

def show_values():

    global total_income, total_expense, balance, tinco2, texp2, bala2
    con = sqlite3.connect(get_db_path("mydatabase3.db"))
    cur = con.cursor()
    cur.execute(f"SELECT SUM(amount) FROM {newuser} WHERE type='Income'")
    total_income = cur.fetchone()[0] or 0
    cur.execute(f"SELECT SUM(amount) FROM {newuser} WHERE type='Expense'")
    total_expense = cur.fetchone()[0] or 0
    balance = total_income - total_expense
    con.close()

    tinco2.configure(text=str(total_income))
    texp2.configure(text=str(total_expense))
    bala2.configure(text=str(balance))

# ------------------ MAIN FRAME (login and sign up page)------------------

f1 = c.CTkFrame(master=root, width=320, height=360, corner_radius=30, bg_color="transparent", fg_color="white")
f1.place(relx=0.5, rely=0.5, anchor="center")

label = c.CTkLabel(master=f1, text="Log into your Account", font=('century gothic', 25, "bold"), text_color="black")
label.place(relx=0.5, y=35, anchor='center')

user= c.CTkEntry(master=f1, placeholder_text="Username", font=('century gothic', 15, "bold"),fg_color="white", text_color="black", width=220, height=50, corner_radius=8)
user.place(x=50, y=80)  

pas = c.CTkEntry(master=f1, placeholder_text="Password", font=('century gothic', 15, "bold"),show="*",fg_color="white", text_color="black", width=220, height=50, corner_radius=8)
pas.place(x=50, y=150)

lb = c.CTkButton(master=f1, width=180, height=40, text="Login",font=('century gothic', 15, "bold"),fg_color="#07adab", hover_color="light blue", corner_radius=8,command=login)
lb.place(x=70, y=220)

rb1= c.CTkButton(master=f1, width=180, height=40, text="Register",font=('century gothic', 15, "bold"),fg_color="blue", hover_color="light gray", corner_radius=8,command=reg) 
rb1.place(x=70, y=280)

root.mainloop()

# END OF CODE 