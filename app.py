

## 🔥 1. app.py (MAIN BACKEND)


from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# DB INIT
conn = sqlite3.connect('database.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)''')

c.execute('''CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER
)''')

conn.commit()
conn.close()

# HOME
@app.route('/')
def home():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT * FROM products")
    products = c.fetchall()
    conn.close()
    return render_template("index.html", products=products)

# REGISTER
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        user = request.form['username']
        pw = request.form['password']
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("INSERT INTO users (username,password) VALUES (?,?)",(user,pw))
        conn.commit()
        conn.close()
        return redirect('/login')
    return render_template("register.html")

# LOGIN
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        user = request.form['username']
        pw = request.form['password']
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?",(user,pw))
        data = c.fetchone()
        conn.close()
        if data:
            session['user'] = user
            return redirect('/')
    return render_template("login.html")

# ADD PRODUCT (ADMIN)
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    price = request.form['price']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO products (name,price) VALUES (?,?)",(name,price))
    conn.commit()
    conn.close()
    return redirect('/')

app.run(debug=True)
	
