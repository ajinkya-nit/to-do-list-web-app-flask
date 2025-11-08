from flask import Blueprint, render_template, redirect,request, url_for, flash, session

from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/')
def view_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    tasks = Task.query.all()
    # template in repo is named `task.html` (singular)
    return render_template('task.html', tasks = tasks)

@tasks_bp.route('/add', methods = ["POST"])

def add_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))

    title = request.form.get('title')
    if title:
        new_tasks = Task(title=title, status='Pending')  # Match case with toggle_status function
        db.session.add(new_tasks) 
        db.session.commit() #"Okay, I'm done. Please save everything to the actual database file now."
        flash('Task Added Successfully', 'success')

    return redirect(url_for('tasks.view_tasks'))

#status --> Pending , On the way , Done

@tasks_bp.route('/toggle/<int:task_id>', methods=["POST"])
#"Whenever a user sends a POST request to /toggle/<some_number>, call the function below this line."

def toggle_status(task_id):
    task = Task.query.get(task_id)
    if task:
        if task.status == 'Pending':
            task.status = 'Working'
        elif task.status == 'Working':
            task.status = 'Done'
        else:
            task.status = 'Pending'
        db.session.commit()
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/clear', methods=["POST"])

def clear_tasks():
    Task.query.delete()
    db.session.commit()
    flash('All tasks cleared!', 'info')
    return redirect(url_for('tasks.view_tasks'))
