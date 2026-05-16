from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Crear base de datos
def init_db():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# Página principal
@app.route('/')
def index():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tareas")
    tareas = cursor.fetchall()

    conn.close()

    return render_template('index.html', tareas=tareas)

# Agregar tarea
@app.route('/add', methods=['POST'])
def add():

    titulo = request.form['titulo'].strip()
    descripcion = request.form['descripcion'].strip()

    # Validación básica
    if not titulo or not descripcion:
        return redirect('/')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tareas (titulo, descripcion) VALUES (?, ?)",
        (titulo, descripcion)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# Eliminar tarea
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tareas WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# Editar tarea
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        titulo = request.form['titulo'].strip()
        descripcion = request.form['descripcion'].strip()

        # Validación básica
        if not titulo or not descripcion:
            return redirect('/')

        cursor.execute(
            "UPDATE tareas SET titulo=?, descripcion=? WHERE id=?",
            (titulo, descripcion, id)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    cursor.execute(
        "SELECT * FROM tareas WHERE id = ?",
        (id,)
    )

    tarea = cursor.fetchone()

    conn.close()

    return render_template('edit.html', tarea=tarea)

if __name__ == '__main__':
    app.run(debug=True)