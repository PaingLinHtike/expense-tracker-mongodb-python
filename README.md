# Personal Expense Tracker (Python + MongoDB + OOP)

A console-based Personal Expense Tracker built using Python, Object-Oriented Programming (OOP), and MongoDB.  
This application lets users record daily expenses, view all transactions, calculate total spending, and delete records using their unique MongoDB-generated IDs.

The project demonstrates clean OOP structure, proper input validation, and seamless integration with MongoDB through PyMongo.

---

## 🚀 Features

### ✔ Add New Expense  
- Enter description, amount, and date  
- Validates empty description  
- Validates amount (must be a positive number)  
- Validates date format (`YYYY-MM-DD`)

### ✔ View All Expenses  
- Displays all records stored in MongoDB  
- Shows: ID, description, amount, date

### ✔ View Total Expenses  
- Calculates sum of all expenses

### ✔ Delete an Expense  
- Delete by entering MongoDB ObjectID  
- Validates incorrect ID formats

### ✔ Persistent Storage  
- All records are stored in a MongoDB collection  
- `_id` is generated automatically

---

## 🛠 Technologies Used

- **Python 3**
- **MongoDB**
- **PyMongo**
- **OOP (Classes + Objects)**

---

## 📂 Project Structure

ExpenseTracker/
│
├── expenseTracker.py
├── README.md
└── requirement.txt

---

## 📦 Installation & Setup

Follow these steps to run the program on your system:

### **1️⃣ Install Python**
Make sure Python 3.8+ is installed.

### **2️⃣ Install MongoDB**
- Install MongoDB Community Server (local)
- Start the MongoDB service  
  *(default connection: `localhost:27017`)*

### **3️⃣ Run the Application**

---

## 📘 Usage Guide

After starting the app, you will see this menu:

Personal Expense Tracker

Add New Expense

View All Expenses

View Total Expenses

Delete an Expense

Exit
Choose an option:

yaml
Copy code

### Example Flow:
1. Choose **1** → Add an expense  
2. Choose **2** → View all expenses  
3. Choose **3** → View total  
4. Choose **4** → Delete using ID  
5. Choose **5** → Exit the program  

---

## 🧪 Input Validation Details

| Input Type       | Validation Applied                                 |
|------------------|-----------------------------------------------------|
| Amount           | Must be numeric and greater than 0                  |
| Date             | Must follow `YYYY-MM-DD` format                     |
| Delete ID        | Must be a valid MongoDB ObjectID                    |

---