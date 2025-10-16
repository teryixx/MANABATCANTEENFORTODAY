from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'canteen_secret_key'


# -----------------------------
# Login Page
# -----------------------------
@app.route('/')
def login_page():
    return render_template('login.html')


# -----------------------------
# Handle Login Form
# -----------------------------
@app.route('/login', methods=['POST'])
def login_user():
    username = request.form.get('username', '').strip()
    role = request.form.get('role')

    if not username or not role:
        flash("Please enter your name and select your role.")
        return redirect(url_for('login_page'))

    session['canteenUser'] = {'username': username, 'role': role}
    return redirect(url_for('home_page'))


# -----------------------------
# Home Page (after login)
# -----------------------------
@app.route('/home')
def home_page():
    user = session.get('canteenUser')
    if not user:
        return redirect(url_for('login_page'))

    return render_template('index.html', user=user)


# -----------------------------
# Logout
# -----------------------------
@app.route('/logout')
def logout_user():
    session.pop('canteenUser', None)
    flash("You have been logged out.")
    return redirect(url_for('login_page'))


# -----------------------------
# Run Flask App
# -----------------------------
if __name__ == '__main__':
    app.run(debug=True)
