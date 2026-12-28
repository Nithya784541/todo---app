from flask import Flask,render_template,request,redirect
from models import db, TodoList

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def dashboard_show():
    TodoList.query.all()
    lists = TodoList.query.all()
    return render_template('dashboard.html',lists=lists)

@app.route('/add_list', methods=['POST'])
def add_list():
    name = request.form['list_name']
    todolist = TodoList(name=name)
    db.session.add(todolist)
    db.session.commit()
    return redirect('/')

@app.route('/delete_list/<int:list_id>', methods=['POST'])
def delete_list(list_id):
    list_item = TodoList.query.get_or_404(list_id)
    db.session.delete(list_item)
    db.session.commit()
    return redirect('/')


if(__name__=="__main__"):
    app.run(debug=True)