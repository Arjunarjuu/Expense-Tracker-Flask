from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

# Create Database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    amount REAL,
    description TEXT
)
""")

conn.commit()
conn.close()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Expense Tracker</title>
    <style>
        body{
            font-family: Arial;
            width: 80%;
            margin: auto;
            padding: 20px;
        }
        input{
            padding:10px;
            margin:5px;
        }
        button{
            padding:10px;
        }
        table{
            width:100%;
            border-collapse:collapse;
            margin-top:20px;
        }
        th,td{
            border:1px solid #ddd;
            padding:10px;
            text-align:center;
        }
        th{
            background:#4CAF50;
            color:white;
        }
        a{
            color:red;
            text-decoration:none;
        }

        .cards{
        display:flex;
        gap:20px;
        margin:20px 0;
        }

        .card{
        flex:1;
        background:#f4f4f4;
        padding:20px;
        border-radius:10px;
        text-align:center;
        box-shadow:0 2px 5px rgba(0,0,0,0.2);
        }

        .card h3{
            margin:0;
        }

        .card p{
            font-size:24px;
            font-weight:bold;
            color:#4CAF50;
        }
    </style>
</head>
<body>

<h2>Expense Tracker</h2>

<form method="POST" action="/add">
    <input type="text" name="category" placeholder="Category" required>
    <input type="number" step="0.01" name="amount" placeholder="Amount" required>
    <input type="text" name="description" placeholder="Description" required>
    <button type="submit">Add Expense</button>
</form>

<div class="cards">

    <div class="card">
        <h3>Total Expense</h3>
        <p>₹{{ total }}</p>
    </div>

    <div class="card">
        <h3>Total Records</h3>
        <p>{{ total_records }}</p>
    </div>

</div>

<table>
<tr>
    <th>ID</th>
    <th>Category</th>
    <th>Amount</th>
    <th>Description</th>
    <th>Action</th>
</tr>

{% for expense in expenses %}
<tr>
    <td>{{ expense[0] }}</td>
    <td>{{ expense[1] }}</td>
    <td>{{ expense[2] }}</td>
    <td>{{ expense[3] }}</td>
    <td>
        <a href="/delete/{{ expense[0] }}">Delete</a>
    </td>
</tr>
{% endfor %}

</table>

</body>
</html>
"""

@app.route("/")
def home():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    cursor.execute("SELECT COUNT(*) FROM expenses")
    total_records = cursor.fetchone()[0]

    conn.close()

    return render_template_string(
        HTML,
        expenses=expenses,
        total=total,
        total_records=total_records
    )

@app.route("/add", methods=["POST"])
def add():
    category = request.form["category"]
    amount = request.form["amount"]
    description = request.form["description"]

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses(category, amount, description) VALUES (?, ?, ?)",
        (category, amount, description)
    )

    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)