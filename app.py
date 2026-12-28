from flask import Flask,render_template,request,redirect
from models import db, TodoList, Item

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
    name = request.form['list_name'].strip()
    if name == '':
        return redirect('/')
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


@app.route('/lists/<int:list_id>')
def list_page(list_id):
    list_item= TodoList.query.get_or_404(list_id)
    items = Item.query.filter_by(list_id=list_id).all()
    return render_template('list_detail.html', list_item=list_item,items=items)


@app.route('/lists/<int:list_id>/add_item', methods=['POST'])
def add_item(list_id):
    name = request.form['item_name'].strip()
    if name == '':
        return redirect(f'/lists/{list_id}')
    item = Item(name=name, list_id=list_id)
    db.session.add(item)
    db.session.commit()
    return redirect(f'/lists/{list_id}')


@app.route('/toggle_item/<int:item_id>', methods=['POST'])
def toggle_item(item_id):
    item = Item.query.get_or_404(item_id)
    item.is_checked = not item.is_checked
    db.session.commit()
    return redirect(f'/lists/{item.list_id}')


@app.route('/delete_item/<int:item_id>', methods=['POST'])
def delete_item(item_id):
    item = Item.query.get_or_404(item_id)
    list_id = item.list_id
    db.session.delete(item)
    db.session.commit()
    return redirect(f'/lists/{list_id}')


if(__name__=="__main__"):
    app.run(debug=True)