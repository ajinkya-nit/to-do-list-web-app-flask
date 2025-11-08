from flask import Blueprint, render_template, request, redirect, url_for, flash, session

auth_bp = Blueprint('auth', __name__)

USER_CREDENTIALS = {
    'username':'admin',
    'password': '1234'
}

@auth_bp.route('/login', methods=["GET", "POST"])

def login():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')

        if username == USER_CREDENTIALS['username'] and password == USER_CREDENTIALS['password']:
            session['user'] = username
            flash('Login Successful', 'success')
            return redirect(url_for('tasks.view_tasks'))  # Redirect to tasks page after successful login
        else:
            flash('Invalid username or password', 'error')
            return redirect(url_for('auth.login'))  # Stay on login page with error
    return render_template('login.html')
    
@auth_bp.route('/logout')

def logout():
    session.pop('user', None)
    flash('Logged out!', 'info')  #here the logged out message is shown and the info represents the message in blue colour
    return redirect(url_for('auth.login'))