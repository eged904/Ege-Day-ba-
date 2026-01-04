from flask import Flask, render_template, request, session
import random
import sqlite3

app = Flask(__name__)
app.secret_key = 'gizli'

def init_db():
    conn = sqlite3.connect('db.sqlite3')
    conn.execute('CREATE TABLE IF NOT EXISTS scores (name TEXT, attempts INTEGER)')
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    if 'number' not in session:
        session['number'] = random.randint(1, 100)
        session['attempts'] = 0
    
    message = ""
    if request.method == 'POST':
        guess = int(request.form['guess'])
        session['attempts'] += 1
        if guess < session['number']:
            message = "Daha yüksek!"
        elif guess > session['number']:
            message = "Daha düşük!"
        else:
            message = f"Tebrikler! {session['attempts']} kerede bildin."
            session.pop('number')
            
    return render_template('index.html', message=message)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)