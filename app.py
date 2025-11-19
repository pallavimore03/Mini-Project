from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# --- MySQL Database Connection ---
db = mysql.connector.connect(
    host="localhost",
    user="root",       # default XAMPP username
    password="",       # leave blank if no password set
    database="movie_db"
)
cursor = db.cursor()

# --- Home Route ---
@app.route('/')
def home():
    return render_template('index.html')

# --- View Movie List ---
@app.route('/view')
def view():
    cursor.execute("SELECT * FROM bookings")
    data = cursor.fetchall()
    return render_template('view.html', bookings=data)

# --- New Booking ---
@app.route('/book', methods=['POST'])
def book():
    student_name = request.form['student_name']
    movie_name = request.form['movie_name']
    show_time = request.form['show_time']
    tickets = request.form['tickets']

    query = "INSERT INTO bookings (student_name, movie_name, show_time, tickets) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (student_name, movie_name, show_time, tickets))
    db.commit()
    return redirect('/view')

# --- Reset Form ---
@app.route('/reset')
def reset():
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
