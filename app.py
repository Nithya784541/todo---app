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
    progress = {}
    for list_item in lists:
        total = Item.query.filter_by(list_id=list_item.id).count()
        read = Item.query.filter_by(list_id=list_item.id, is_checked=True).count()
        progress[list_item.id] = {'done': read, 'total': total}
    return render_template('dashboard.html',lists=lists,progress=progress)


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


from flask import jsonify

@app.route('/api/lists', methods=['GET'])
def api_lists():
    authors = TodoList.query.all()
    result = []
    for list_item in authors:
        total = Item.query.filter_by(list_id=list_item.id).count()
        done = Item.query.filter_by(list_id=list_item.id, is_checked=True).count()
        result.append({'id': list_item.id, 'name': list_item.name, 'total': total, 'done': done})
    return jsonify(result), 200


@app.route('/api/lists', methods=['POST'])
def api_add_list():
    data = request.get_json()
    name = data.get('name', '').strip()
    if name == '' or len(name) > 100:
        return jsonify({'error': 'Name is required (max 100 characters)'}), 400
    todolist = TodoList(name=name)
    db.session.add(todolist)
    db.session.commit()
    return jsonify({'id': todolist.id, 'name': todolist.name}), 201


@app.route('/api/lists/<int:list_id>', methods=['GET'])
def api_list(list_id):
    list_item = db.session.get(TodoList, list_id)
    if list_item is None:
        return jsonify({'error':'List not found'}),404
    total = Item.query.filter_by(list_id=list_id).count()
    done = Item.query.filter_by(list_id=list_id, is_checked=True).count()
    return jsonify({'id': list_item.id, 'name': list_item.name, 'total': total, 'done': done}), 200
       
    
@app.route('/api/lists/<int:list_id>', methods=['PUT'])
def api_update_list(list_id):
    list_item = db.session.get(TodoList, list_id)
    if list_item is None:
        return jsonify({'error': 'List not found'}), 404

    data = request.get_json()
    name = data.get('name', '').strip()

    if name == '' or len(name) > 100:
        return jsonify({'error': 'Name is required (max 100 characters)'}), 400

    list_item.name = name
    db.session.commit()

    return jsonify({'id': list_item.id, 'name': list_item.name}), 200



@app.route('/api/lists/<int:list_id>', methods=['DELETE'])
def api_delete_list(list_id):
    list_item = db.session.get(TodoList, list_id)
    if list_item is None:
        return jsonify({'error': 'List not found'}), 404

    db.session.delete(list_item)
    db.session.commit()

    return jsonify({'message': 'List deleted successfully'}), 200




@app.route('/api/items/<int:item_id>', methods=['PUT'])
def api_toggle_item(item_id):
    item = db.session.get(Item, item_id)
    if item is None:
        return jsonify({'error': 'Item not found'}), 404
    item.is_checked = not item.is_checked
    db.session.commit()
    total = Item.query.filter_by(list_id=item.list_id).count()
    done = Item.query.filter_by(list_id=item.list_id, is_checked=True).count()
    return jsonify({'id': item.id, 'is_checked': item.is_checked, 'total': total, 'done': done}), 200


@app.route('/api/lists/<int:list_id>/items', methods=['POST'])
def api_add_item(list_id):
    list_item = db.session.get(TodoList, list_id)
    if list_item is None:
        return jsonify({'error': 'List not found'}), 404
    data = request.get_json()
    name = data.get('name', '').strip()
    if name == '' or len(name) > 100:
        return jsonify({'error': 'Name is required (max 100 characters)'}), 400
    item = Item(name=name, list_id=list_id)
    db.session.add(item)	
    db.session.commit()
    return jsonify({'id': item.id, 'name': item.name, 'list_id': item.list_id}), 201


@app.route('/api/items/<int:item_id>', methods=['DELETE'])
def api_delete_item(item_id):
    item = db.session.get(Item, item_id)
    if item is None:
        return jsonify({'error': 'Item not found'}), 404
    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Item deleted'}), 200



if(__name__=="__main__"):
    app.run(debug=True)