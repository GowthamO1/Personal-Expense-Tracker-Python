import sqlite3


def create_connection():
    connection = sqlite3.connect("expenses.db")
    return connection


def create_table():
    connection = create_connection()

    query = """
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL,
        category TEXT NOT NULL,
        description TEXT,
        expense_date TEXT NOT NULL
    );
    """

    connection.execute(query)
    connection.commit()
    connection.close()

    print("Expenses table created successfully!")

def add_expense(amount, category, description, expense_date):

    connection = create_connection()

    query = """
    INSERT INTO expenses
    (amount, category, description, expense_date)
    VALUES (?, ?, ?, ?)
    """

    connection.execute(
        query,
        (amount, category, description, expense_date)
    )

    connection.commit()
    connection.close()

    print("Expense added successfully!")

def get_expenses():

    connection = create_connection()

    query = "SELECT * FROM expenses"

    expenses = connection.execute(query).fetchall()

    connection.close()

    return expenses

def update_expense(expense_id, amount, category, description, expense_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET amount = ?, category = ?, description = ?, expense_date = ?
        WHERE id = ?
    """, (amount, category, description, expense_date, expense_id))

    conn.commit()
    conn.close()

    print("Expense updated successfully!")

def delete_expense(expense_id):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    print("Expense deleted successfully!")
if __name__ == "__main__":
    create_table()
    all_expenses = get_expenses()

    print(all_expenses)