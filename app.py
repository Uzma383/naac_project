from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

# --------------------------
# INIT APP + DB
# --------------------------
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///naac.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = "supersecret"  # for flash messages

db = SQLAlchemy(app)

# --------------------------
# TABLES / MODELS
# --------------------------
class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    program = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f"<Department {self.name}>"

class Faculty(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    qualification = db.Column(db.String(50))
    department = db.Column(db.String(50))

    def __repr__(self):
        return f"<Faculty {self.name}>"

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll_no = db.Column(db.String(20), unique=True)
    department = db.Column(db.String(50))
    year = db.Column(db.String(10))

    def __repr__(self):
        return f"<Student {self.name}>"

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(100), nullable=False)
    course_code = db.Column(db.String(20))
    department = db.Column(db.String(50))
    credits = db.Column(db.Integer)

    def __repr__(self):
        return f"<Course {self.course_name}>"

# --------------------------
# CREATE DB
# --------------------------
with app.app_context():
    db.create_all()
    print("✅ Database created with all 4 tables!")

# --------------------------
# ROUTES / CRUD
# --------------------------

# DASHBOARD
@app.route("/")
def dashboard():
    # Fetch counts for cards
    total_departments = Department.query.count()
    total_faculty = Faculty.query.count()
    total_students = Student.query.count()
    total_courses = Course.query.count()

    # Fetch department summary for table
    dept_summary = db.session.query(
        Department.name,
        Department.program,
        db.func.count(Faculty.id).label("faculty_count")
    ).outerjoin(Faculty, Department.name == Faculty.department)\
     .group_by(Department.name, Department.program)\
     .all()

    return render_template(
        "dashboard.html",
        total_departments=total_departments,
        total_faculty=total_faculty,
        total_students=total_students,
        total_courses=total_courses,
        dept_summary=dept_summary
    )


# --------------------------
# DEPARTMENTS CRUD
# --------------------------
@app.route("/departments")
def departments_page():
    departments = Department.query.all()
    return render_template("departments.html", departments=departments)

@app.route("/departments/add", methods=["POST"])
def add_department():
    name = request.form['name']
    program = request.form['program']
    new_dep = Department(name=name, program=program)
    db.session.add(new_dep)
    db.session.commit()
    flash("Department added successfully!")
    return redirect(url_for('departments_page'))

@app.route("/departments/edit/<int:id>", methods=["POST"])
def edit_department(id):
    dep = Department.query.get_or_404(id)
    dep.name = request.form['name']
    dep.program = request.form['program']
    db.session.commit()
    flash("Department updated successfully!")
    return redirect(url_for('departments_page'))

@app.route("/departments/delete/<int:id>", methods=["GET"])
def delete_department(id):
    dep = Department.query.get_or_404(id)
    db.session.delete(dep)
    db.session.commit()
    flash("Department deleted successfully!")
    return redirect(url_for('departments_page'))

# --------------------------
# FACULTY CRUD
# --------------------------
@app.route("/faculty")
def faculty_page():
    faculty_list = Faculty.query.all()
    return render_template("faculty.html", faculty=faculty_list)

@app.route("/faculty/add", methods=["POST"])
def add_faculty():
    name = request.form['name']
    qualification = request.form['qualification']
    department = request.form['department']
    new_fac = Faculty(name=name, qualification=qualification, department=department)
    db.session.add(new_fac)
    db.session.commit()
    flash("Faculty added successfully!")
    return redirect(url_for('faculty_page'))

@app.route("/faculty/edit/<int:id>", methods=["POST"])
def edit_faculty(id):
    fac = Faculty.query.get_or_404(id)
    fac.name = request.form['name']
    fac.qualification = request.form['qualification']
    fac.department = request.form['department']
    db.session.commit()
    flash("Faculty updated successfully!")
    return redirect(url_for('faculty_page'))

@app.route("/faculty/delete/<int:id>", methods=["GET"])
def delete_faculty(id):
    fac = Faculty.query.get_or_404(id)
    db.session.delete(fac)
    db.session.commit()
    flash("Faculty deleted successfully!")
    return redirect(url_for('faculty_page'))

# --------------------------
# STUDENTS CRUD
# --------------------------
@app.route("/students")
def students_page():
    students = Student.query.all()
    return render_template("students.html", students=students)

@app.route("/students/add", methods=["POST"])
def add_student():
    name = request.form['name']
    roll_no = request.form['roll_no']
    department = request.form['department']
    year = request.form['year']
    new_stud = Student(name=name, roll_no=roll_no, department=department, year=year)
    db.session.add(new_stud)
    db.session.commit()
    flash("Student added successfully!")
    return redirect(url_for('students_page'))

@app.route("/students/edit/<int:id>", methods=["POST"])
def edit_student(id):
    stud = Student.query.get_or_404(id)
    stud.name = request.form['name']
    stud.roll_no = request.form['roll_no']
    stud.department = request.form['department']
    stud.year = request.form['year']
    db.session.commit()
    flash("Student updated successfully!")
    return redirect(url_for('students_page'))

@app.route("/students/delete/<int:id>", methods=["GET"])
def delete_student(id):
    stud = Student.query.get_or_404(id)
    db.session.delete(stud)
    db.session.commit()
    flash("Student deleted successfully!")
    return redirect(url_for('students_page'))

# --------------------------
# COURSES CRUD
# --------------------------
@app.route("/courses")
def courses_page():
    courses = Course.query.all()
    return render_template("courses.html", courses=courses)

@app.route("/courses/add", methods=["POST"])
def add_course():
    course_name = request.form['course_name']
    course_code = request.form['course_code']
    department = request.form['department']
    credits = request.form['credits']
    new_course = Course(course_name=course_name, course_code=course_code,
                        department=department, credits=credits)
    db.session.add(new_course)
    db.session.commit()
    flash("Course added successfully!")
    return redirect(url_for('courses_page'))

@app.route("/courses/edit/<int:id>", methods=["POST"])
def edit_course(id):
    course = Course.query.get_or_404(id)
    course.course_name = request.form['course_name']
    course.course_code = request.form['course_code']
    course.department = request.form['department']
    course.credits = request.form['credits']
    db.session.commit()
    flash("Course updated successfully!")
    return redirect(url_for('courses_page'))

@app.route("/courses/delete/<int:id>", methods=["GET"])
def delete_course(id):
    course = Course.query.get_or_404(id)
    db.session.delete(course)
    db.session.commit()
    flash("Course deleted successfully!")
    return redirect(url_for('courses_page'))

# --------------------------
# REPORTS PAGE
# --------------------------
@app.route("/reports")
def reports_page():
    # Get all departments
    departments = Department.query.all()

    # Prepare a list with counts per department
    dept_data = []
    total_students = 0
    total_faculty = 0
    total_courses = 0

    for dept in departments:
        student_count = Student.query.filter_by(department=dept.name).count()
        faculty_count = Faculty.query.filter_by(department=dept.name).count()
        course_count = Course.query.filter_by(department=dept.name).count()

        # Accumulate totals
        total_students += student_count
        total_faculty += faculty_count
        total_courses += course_count

        dept_data.append({
            "name": dept.name,
            "student_count": student_count,
            "faculty_count": faculty_count,
            "course_count": course_count
        })

    return render_template(
        "reports.html",
        departments=dept_data,
        total_students=total_students,
        total_faculty=total_faculty,
        total_courses=total_courses
    )



# --------------------------
# RUN APP
# --------------------------
if __name__ == "__main__":
    app.run(debug=True)
