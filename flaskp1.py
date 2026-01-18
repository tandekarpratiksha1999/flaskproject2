from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# MySQL Config
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'
app.config['MYSQL_DB'] = 'library'

mysql = MySQL(app)

   
@app.route("/")
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users")
    data = cur.fetchall()
    cur.close()
    return render_template("index.html", users=data)

 
@app.route("/add", methods=["GET","POST"])
def add():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        book = request.form['book']

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users(name,email,book) VALUES(%s,%s,%s)", (name,email,book))
        mysql.connection.commit()
        cur.close()
        return redirect("/")
    return render_template("add.html")

 
@app.route("/delete/<int:id>")
def delete(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM users WHERE id=%s",[id])
    mysql.connection.commit()
    cur.close()
    return redirect("/")

 
@app.route("/edit/<int:id>")
def edit(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE id=%s",[id])
    data = cur.fetchone()
    cur.close()
    return render_template("edit.html", user=data)

 
@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    name = request.form['name']
    email = request.form['email']
    book = request.form['book']

    cur = mysql.connection.cursor()
    cur.execute("UPDATE users SET name=%s,email=%s,book=%s WHERE id=%s",(name,email,book,id))
    mysql.connection.commit()
    cur.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)