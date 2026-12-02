from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# NUEVA BASE DE DATOS LIMPIA (se olvida completamente de escuela.db)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///registro_aspirantes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo de Aspirantes
class Alumno(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    telefono_alumno = db.Column(db.String(20), nullable=False)
    telefono_tutor = db.Column(db.String(20), nullable=False)
    secundaria = db.Column(db.String(100), nullable=False)
    colonia = db.Column(db.String(100), nullable=False)
    carrera_interes = db.Column(db.String(100), nullable=False)

# Crear la nueva base de datos vacía al iniciar
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    alumnos = Alumno.query.order_by(Alumno.id.desc()).all()
    total = len(alumnos)
    prog = len([a for a in alumnos if 'Programación' in a.carrera_interes])
    mantenimiento = len([a for a in alumnos if 'Mantenimiento' in a.carrera_interes])
    ia = len([a for a in alumnos if 'Inteligencia Artificial' in a.carrera_interes])
    
    return render_template(
        'index.html', 
        alumnos=alumnos, 
        total=total, 
        prog=prog, 
        mantenimiento=mantenimiento, 
        ia=ia
    )

@app.route('/guardar', methods=['POST'])
def guardar():
    alumno_id = request.form.get('id')
    if alumno_id:
        alumno = Alumno.query.get(alumno_id)
        if alumno:
            alumno.nombre = request.form['nombre']
            alumno.apellidos = request.form['apellidos']
            alumno.telefono_alumno = request.form['telefono_alumno']
            alumno.telefono_tutor = request.form['telefono_tutor']
            alumno.secundaria = request.form['secundaria']
            alumno.colonia = request.form['colonia']
            alumno.carrera_interes = request.form['carrera_interes']
    else:
        nuevo = Alumno(
            nombre=request.form['nombre'],
            apellidos=request.form['apellidos'],
            telefono_alumno=request.form['telefono_alumno'],
            telefono_tutor=request.form['telefono_tutor'],
            secundaria=request.form['secundaria'],
            colonia=request.form['colonia'],
            carrera_interes=request.form['carrera_interes']
        )
        db.session.add(nuevo)
    
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/eliminar/<int:id>')
def eliminar(id):
    alumno = Alumno.query.get(id)
    if alumno:
        db.session.delete(alumno)
        db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)