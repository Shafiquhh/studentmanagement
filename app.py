import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from forms import StudentForm

app = Flask(__name__, instance_path='/tmp/instance')

app.config['SECRET_KEY'] = os.environ.get(
    'SECRET_KEY',
    'dev-only-secret-key'
)

database_url = os.environ.get('DATABASE_URL')

if database_url:
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url.replace(
        'postgresql://', 'postgresql+psycopg://', 1
    )
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'

db = SQLAlchemy(app)
csrf = CSRFProtect(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    course = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    form = StudentForm()

    if form.validate_on_submit():
        new_student = Student(
            name=form.name.data,
            age=form.age.data,
            course=form.course.data
        )

        db.session.add(new_student)
        db.session.commit()

        flash('Student added successfully!', 'success')
        return redirect(url_for('students'))

    return render_template('add_student.html', form=form)

@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    student = Student.query.get_or_404(student_id)
    form = StudentForm(obj=student)

    if form.validate_on_submit():
        student.name = form.name.data
        student.age = form.age.data
        student.course = form.course.data

        db.session.commit()

        flash('Student updated successfully!', 'success')
        return redirect(url_for('students'))

    return render_template('edit_student.html', form=form, student=student)

@app.route('/delete_student/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('students'))

@app.route('/students',methods=['GET'])
def students():
    search = request.args.get('search', '').strip()

    if search:
        students = Student.query.filter(
            (Student.name.ilike(f'%{search}%')) |
            (Student.course.ilike(f'%{search}%'))
        ).all()
    else:
        students = Student.query.all()
    return render_template('students.html', students=students)

if __name__ == '__main__':
    app.run(debug=False)
