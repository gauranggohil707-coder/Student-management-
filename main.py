from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy

app2 = Flask(__name__)

app2.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'

db = SQLAlchemy(app2)

class Student(db.Model):
    id = db.Column(db.Integer ,primary_key = True )
    student_name = db.Column(db.String(100) , nullable = False)
    student_id = db.Column(db.Integer , unique = True)
    student_cgpa = db.Column(db.Float,nullable = False)
    student_branch = db.Column(db.String(50) , nullable = False)

    def __repr__(self):
        return f"{self.student_name} - {self.student_id} - {self.student_branch} - {self.student_cgpa}"
    
with app2.app_context():
    db.create_all()
    
@app2.route('/')
def home():
   students = Student.query.all()
   search = request.args.get('search')
   if search:

        students = Student.query.filter(
            Student.student_name.contains(search)).all()

   else:

        students = Student.query.all()

   return render_template(
        'index.html',
        students=students
    )

@app2.route('/add_student', methods=['POST'])
def add_student():
    student_name = request.form['student_name']
    student_id = int(request.form['student_id'])
    student_cgpa = float(request.form['student_cgpa'])
    student_branch = request.form['student_branch']
    db.session.add(Student(student_name=student_name, student_id=student_id, student_cgpa=student_cgpa, student_branch=student_branch))
    db.session.commit()
    return redirect('/')

@app2.route('/delete/<int:id>')
def delete(id):
    delete_student = Student.query.get_or_404(id)
    db.session.delete(delete_student)
    db.session.commit()
    return redirect('/')

@app2.route('/edit/<int:id>')
def edit(id):
    edit_student = Student.query.get_or_404(id)
    db.session.commit()
    return render_template('edit.html', student=edit_student)
    
@app2.route('/update/<int:id>',methods = ['POST'])
def update(id):
    updated = Student.query.get(id)
    updated.student_name = request.form['student_name']
    updated.student_id = int(request.form['student_id'])
    updated.student_cgpa = float(request.form['student_cgpa'])
    updated.student_branch = request.form['student_branch']
    db.session.commit()
    return redirect('/')
@app2.route('/students')
def student():
    return render_template('students.html',students = Student.query.all())


if __name__ == '__main__':
   app2.run(host="0.0.0.0", port=5000, debug=True)