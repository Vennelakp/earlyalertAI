from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Dummy data storage (in-memory)
user_data = {}
symptom_data = {}

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    email = request.form['email']
    password = request.form['password']
    # For demo: no authentication, just store email
    session['email'] = email
    return redirect(url_for('homepage'))

@app.route('/homepage')
def homepage():
    if 'email' not in session:
        return redirect(url_for('login'))
    return render_template('homepage.html')

@app.route('/patientdetail', methods=['GET', 'POST'])
def patientdetail():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        session['patient'] = {'name': name, 'age': age, 'gender': gender}
        return redirect(url_for('symptoms'))
    return render_template('patientdetail.html')

@app.route('/symptoms', methods=['GET', 'POST'])
def symptoms():
    if request.method == 'POST':
        symptom = request.form['symptom']
        session['symptom'] = symptom
        return redirect(url_for('prescription'))
    return render_template('symptoms.html')

@app.route('/prescription')
def prescription():
    return render_template('prescription.html')

if __name__ == '__main__':
    app.run(debug=True)
