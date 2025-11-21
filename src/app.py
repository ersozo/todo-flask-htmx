from flask import Flask, render_template, request, jsonify
import uuid

app = Flask(__name__)

# In-memory storage
todos = [
    {'id': '1', 'title': 'Buy groceries', 'completed': False},
    {'id': '2', 'title': 'Walk the dog', 'completed': True},
]

@app.route('/')
def index():
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add_todo():
    title = request.form.get('title')
    if title:
        new_todo = {
            'id': str(uuid.uuid4()),
            'title': title,
            'completed': False
        }
        todos.append(new_todo)
        # Return the partial for the new item
        return render_template('todo_item.html', todo=new_todo)
    return '', 400

@app.route('/toggle/<todo_id>', methods=['POST'])
def toggle_todo(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = not todo['completed']
            return render_template('todo_item.html', todo=todo)
    return '', 404

@app.route('/delete/<todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    todos = [t for t in todos if t['id'] != todo_id]
    return ''

if __name__ == '__main__':
    app.run(debug=True)
