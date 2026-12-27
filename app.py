from flask import Flask,render_template
from models import db, TodoList

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
db.init_app(app)

@app.route('/')
def dashboard_show():
    return render_template('dashboard.html')



if(__name__=="__main__"):
    app.run(debug=True)