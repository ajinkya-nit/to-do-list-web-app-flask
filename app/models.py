#it will represent the tables in my database

from app import db

#here task is the table and id,title,status is coulmn
class Task(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(100), nullable = False)
    status = db.Column(db.String(20), default = "Pending")
