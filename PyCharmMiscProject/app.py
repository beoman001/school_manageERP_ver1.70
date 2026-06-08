import os
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///school.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = "schoolerp_secret_key"

# Fix: Added UPLOAD_FOLDER configuration
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

db = SQLAlchemy(app)


# ==========================================
# DATABASE MODELS
# ==========================================

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    roll_no = db.Column(db.String(20))
    student_class = db.Column(db.String(20))
    division = db.Column(db.String(10))
    parent_name = db.Column(db.String(100))
    parent_phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    password = db.Column(db.String(255))  # Increased length for hashes


class Teacher(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    teacher_id = db.Column(db.String(50))
    subject = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    password = db.Column(db.String(255))


class Parent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    student_roll_no = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    password = db.Column(db.String(255))


class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    password = db.Column(db.String(255))


class Principal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    password = db.Column(db.String(255))


class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    roll_no = db.Column(db.String(50))
    student_name = db.Column(db.String(100))
    date = db.Column(db.String(50))
    status = db.Column(db.String(20))


class Marks(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    roll_no = db.Column(db.String(50))
    student_name = db.Column(db.String(100))
    subject = db.Column(db.String(100))
    exam_name = db.Column(db.String(100))
    marks = db.Column(db.Integer)


class Fee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    roll_no = db.Column(db.String(50))
    student_name = db.Column(db.String(100))
    student_class = db.Column(db.String(50))
    total_fee = db.Column(db.Integer)
    paid_fee = db.Column(db.Integer)
    balance_fee = db.Column(db.Integer)
    status = db.Column(db.String(20))


class Timetable(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_class = db.Column(db.String(50))
    day = db.Column(db.String(50))
    period1 = db.Column(db.String(100))
    period2 = db.Column(db.String(100))
    period3 = db.Column(db.String(100))
    period4 = db.Column(db.String(100))
    period5 = db.Column(db.String(100))
    period6 = db.Column(db.String(100))
    period7 = db.Column(db.String(100))
    period8 = db.Column(db.String(100))


class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(100))
    title = db.Column(db.String(200))
    filename = db.Column(db.String(300))


class Assignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    subject = db.Column(db.String(100))
    due_date = db.Column(db.String(50))


class Submission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100))
    assignment_title = db.Column(db.String(200))
    filename = db.Column(db.String(300))


# Fix: Consolidated the two BusFee models into one
class BusFee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100))
    route_name = db.Column(db.String(100))
    distance = db.Column(db.Float)
    fee = db.Column(db.Float)


class Announcement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    message = db.Column(db.Text)
    sender = db.Column(db.String(100))


class ChatMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender = db.Column(db.String(100))
    receiver = db.Column(db.String(100))
    message = db.Column(db.Text)


class CertificateRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100))
    roll_no = db.Column(db.String(50))
    request_type = db.Column(db.String(50))
    status = db.Column(db.String(50))


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

# Fix: Consolidated all app_context blocks
with app.app_context():
    db.create_all()

    # Create default Admin
    if not Admin.query.filter_by(email="admin@gmail.com").first():
        hashed_pw = generate_password_hash("admin123")
        db.session.add(Admin(name="Administrator", email="admin@gmail.com", password=hashed_pw))

    # Create default Principal
    if not Principal.query.filter_by(email="principal@gmail.com").first():
        hashed_pw = generate_password_hash("principal123")
        db.session.add(Principal(name="Principal", email="principal@gmail.com", password=hashed_pw))

    db.session.commit()
with app.app_context():
    db.create_all()

    # 1. Create the one and only Admin
    if not Admin.query.filter_by(email="administrator").first():
        hashed_pw = generate_password_hash("admin123")
        db.session.add(
            Admin(
                name="Administrator",
                email="administrator",  # This is what you will type into the Username box
                password=hashed_pw
            )
        )

    # 2. Create default Principal
    if not Principal.query.filter_by(email="principal@gmail.com").first():
        hashed_pw = generate_password_hash("principal123")
        db.session.add(
            Principal(
                name="Principal",
                email="principal@gmail.com",
                password=hashed_pw
            )
        )

    db.session.commit()

# ==========================================
# ROUTES
# ==========================================

@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    role = request.form.get("role")
    username = request.form.get("username")
    password = request.form.get("password")

    # Fix: Added check_password_hash for security
    if role == "Admin":
        user = Admin.query.filter_by(email=username).first()
        if user and check_password_hash(user.password, password):
            return redirect("/admin")

    elif role == "Teacher":
        user = Teacher.query.filter_by(email=username).first()
        if user and check_password_hash(user.password, password):
            return redirect("/teacher")

    elif role == "Student":
        user = Student.query.filter_by(email=username).first()
        if user and check_password_hash(user.password, password):
            return redirect("/student")

    elif role == "Parent":
        user = Parent.query.filter_by(email=username).first()
        if user and check_password_hash(user.password, password):
            return redirect("/parent")

    elif role == "Principal":
        user = Principal.query.filter_by(email=username).first()
        if user and check_password_hash(user.password, password):
            return redirect("/principal")

    return "<h1>Invalid Login</h1><a href='/'>Back To Login</a>"


# --- Dashboards ---
@app.route("/admin")
def admin():
    return render_template("admin_dashboard.html",
                           student_count=Student.query.count(),
                           teacher_count=Teacher.query.count(),
                           parent_count=Parent.query.count())


@app.route("/teacher")
def teacher(): return render_template("teacher_dashboard.html")


@app.route("/student")
def student(): return render_template("student_dashboard.html")


@app.route("/principal")
def principal(): return render_template("principal_dashboard.html")


@app.route("/parent")
def parent(): return render_template("parent_dashboard.html")


# --- Render Template Routes ---
@app.route("/add-student")
def add_student(): return render_template("add_student.html")


@app.route("/add-teacher")
def add_teacher(): return render_template("add_teacher.html")


@app.route("/add-parent")
def add_parent(): return render_template("add_parent.html")


@app.route("/fee-management")
def fee_management(): return render_template("fee_management.html")


@app.route("/bus-fee-management")
def bus_fee_management(): return render_template("bus_fee_management.html")


@app.route("/exam-management")
def exam_management(): return render_template("exam_management.html")


@app.route("/timetable-management")
def timetable_management(): return render_template("timetable_management.html")


@app.route("/mark-attendance")
def mark_attendance(): return render_template("mark_attendance.html")


@app.route("/enter-marks")
def enter_marks(): return render_template("enter_marks.html")


@app.route("/upload-notes")
def upload_notes(): return render_template("upload_notes.html")


@app.route("/create-assignment")
def create_assignment(): return render_template("create_assignment.html")


@app.route("/view-attendance")
def view_attendance(): return render_template("view_attendance.html")


@app.route("/exam-schedule")
def exam_schedule(): return render_template("exam_schedule.html")


@app.route("/request-tc")
def request_tc(): return render_template("request_tc.html")


@app.route("/request-migration")
def request_migration(): return render_template("request_migration.html")


@app.route("/submit-assignment")
def submit_assignment(): return render_template("submit_assignment.html")


@app.route("/create-announcement")
def create_announcement(): return render_template("create_announcement.html")


@app.route("/chat")
def chat(): return render_template("chat.html")


# --- Student Management ---
@app.route("/manage-students")
def manage_students():
    return render_template("manage_students.html", students=Student.query.all())


@app.route("/save-student", methods=["POST"])
def save_student():
    hashed_pw = generate_password_hash(request.form.get("password"))
    student = Student(
        name=request.form.get("name"),
        roll_no=request.form.get("roll_no"),
        student_class=request.form.get("student_class"),
        division=request.form.get("division"),
        parent_name=request.form.get("parent_name"),
        parent_phone=request.form.get("parent_phone"),
        email=request.form.get("email"),
        password=hashed_pw
    )
    db.session.add(student)
    db.session.commit()
    return redirect("/manage-students")


@app.route("/edit-student/<int:id>")
def edit_student(id):
    return render_template("edit_student.html", student=Student.query.get(id))


@app.route("/update-student/<int:id>", methods=["POST"])
def update_student(id):
    student = Student.query.get(id)
    student.name = request.form.get("name")
    student.roll_no = request.form.get("roll_no")
    student.student_class = request.form.get("student_class")
    db.session.commit()
    return redirect("/manage-students")


@app.route("/delete-student/<int:id>")
def delete_student(id):
    db.session.delete(Student.query.get(id))
    db.session.commit()
    return redirect("/manage-students")


# --- Teacher Management ---
@app.route("/manage-teachers")
def manage_teachers():
    return render_template("manage_teachers.html", teachers=Teacher.query.all())


@app.route("/save-teacher", methods=["POST"])
def save_teacher():
    hashed_pw = generate_password_hash(request.form.get("password"))
    teacher = Teacher(
        name=request.form.get("name"),
        teacher_id=request.form.get("teacher_id"),
        subject=request.form.get("subject"),
        phone=request.form.get("phone"),
        email=request.form.get("email"),
        password=hashed_pw
    )
    db.session.add(teacher)
    db.session.commit()
    return redirect("/manage-teachers")


@app.route("/edit-teacher/<int:id>")
def edit_teacher(id):
    return render_template("edit_teacher.html", teacher=Teacher.query.get(id))


@app.route("/update-teacher/<int:id>", methods=["POST"])
def update_teacher(id):
    teacher = Teacher.query.get(id)
    teacher.name = request.form.get("name")
    teacher.teacher_id = request.form.get("teacher_id")
    teacher.subject = request.form.get("subject")
    db.session.commit()
    return redirect("/manage-teachers")


@app.route("/delete-teacher/<int:id>")
def delete_teacher(id):
    db.session.delete(Teacher.query.get(id))
    db.session.commit()
    return redirect("/manage-teachers")


# --- Parent Management ---
@app.route("/manage-parents")
def manage_parents():
    return render_template("manage_parents.html", parents=Parent.query.all())


@app.route("/save-parent", methods=["POST"])
def save_parent():
    hashed_pw = generate_password_hash(request.form.get("password"))
    parent = Parent(
        name=request.form.get("name"),
        student_roll_no=request.form.get("student_roll_no"),
        phone=request.form.get("phone"),
        email=request.form.get("email"),
        password=hashed_pw
    )
    db.session.add(parent)
    db.session.commit()
    return redirect("/manage-parents")


# --- Academics & Files ---
@app.route("/save-attendance", methods=["POST"])
def save_attendance():
    attendance = Attendance(
        roll_no=request.form.get("roll_no"),
        student_name=request.form.get("student_name"),
        date=request.form.get("date"),
        status=request.form.get("status")
    )
    db.session.add(attendance)
    db.session.commit()
    return redirect("/attendance-report")


@app.route("/attendance-report")
def attendance_report():
    return render_template("attendance_report.html", records=Attendance.query.all())


@app.route("/save-marks", methods=["POST"])
def save_marks():
    mark = Marks(
        roll_no=request.form.get("roll_no"),
        student_name=request.form.get("student_name"),
        subject=request.form.get("subject"),
        exam_name=request.form.get("exam_name"),
        marks=request.form.get("marks")
    )
    db.session.add(mark)
    db.session.commit()
    return redirect("/marks-report")


@app.route("/marks-report")
def marks_report():
    return render_template("marks_report.html", marks=Marks.query.all())


@app.route("/view-marks")
def view_marks():
    return render_template("view_marks.html", marks=Marks.query.all())


@app.route("/save-notes", methods=["POST"])
def save_notes():
    if "file" in request.files:
        file = request.files["file"]
        if file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
            note = Notes(
                subject=request.form.get("subject"),
                title=request.form.get("title"),
                filename=filename
            )
            db.session.add(note)
            db.session.commit()
    return redirect("/notes-library")


@app.route("/notes-library")
@app.route("/download-notes")  # Fix: Consolidated duplicate routes
def notes_library():
    return render_template("notes_library.html", notes=Notes.query.all())


@app.route("/save-assignment", methods=["POST"])
def save_assignment():
    assignment = Assignment(
        title=request.form.get("title"),
        subject=request.form.get("subject"),
        due_date=request.form.get("due_date")
    )
    db.session.add(assignment)
    db.session.commit()
    return redirect("/assignment-list")


@app.route("/assignment-list")
def assignment_list():
    return render_template("assignment_list.html", assignments=Assignment.query.all())


@app.route("/save-submission", methods=["POST"])
def save_submission():
    if "file" in request.files:
        file = request.files["file"]
        if file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
            submission = Submission(
                student_name=request.form.get("student_name"),
                assignment_title=request.form.get("assignment_title"),
                filename=filename
            )
            db.session.add(submission)
            db.session.commit()
    return redirect("/view-submissions")


@app.route("/view-submissions")
def view_submissions():
    return render_template("view_submissions.html", submissions=Submission.query.all())


# --- Finance (Fees) ---
@app.route("/save-fee", methods=["POST"])
def save_fee():
    total_fee = int(request.form.get("total_fee", 0))
    paid_fee = int(request.form.get("paid_fee", 0))
    balance_fee = total_fee - paid_fee
    status = "Paid" if balance_fee == 0 else "Pending"

    fee = Fee(
        roll_no=request.form.get("roll_no"),
        student_name=request.form.get("student_name"),
        student_class=request.form.get("student_class"),
        total_fee=total_fee,
        paid_fee=paid_fee,
        balance_fee=balance_fee,
        status=status
    )
    db.session.add(fee)
    db.session.commit()
    return redirect("/fee-report")


@app.route("/fee-report")
@app.route("/view-fees")
def fee_report():
    return render_template("fee_report.html", fees=Fee.query.all())


# Fix: Consolidated the duplicate save-bus-fee logic
@app.route("/save-bus-fee", methods=["POST"])
def save_bus_fee():
    distance = float(request.form.get("distance", 0))

    # Using the tier logic from your first definition
    if distance <= 5:
        fee = 500
    elif distance <= 10:
        fee = 1000
    elif distance <= 15:
        fee = 1500
    elif distance <= 20:
        fee = 2000
    else:
        fee = 2500

    bus = BusFee(
        student_name=request.form.get("student_name"),
        route_name=request.form.get("route_name"),
        distance=distance,
        fee=fee
    )
    db.session.add(bus)
    db.session.commit()
    return redirect("/bus-fee-report")


@app.route("/bus-fee-report")
@app.route("/view-bus-fees")
@app.route("/view-bus-fee")
def bus_fee_report():
    return render_template("bus_fee_report.html", fees=BusFee.query.all())


# --- Timetable & Communications ---
@app.route("/save-timetable", methods=["POST"])
def save_timetable():
    timetable = Timetable(
        student_class=request.form.get("student_class"),
        day=request.form.get("day"),
        period1=request.form.get("period1"),
        period2=request.form.get("period2"),
        period3=request.form.get("period3"),
        period4=request.form.get("period4"),
        period5=request.form.get("period5"),
        period6=request.form.get("period6"),
        period7=request.form.get("period7"),
        period8=request.form.get("period8")
    )
    db.session.add(timetable)
    db.session.commit()
    return redirect("/view-timetable")


@app.route("/save-announcement", methods=["POST"])
def save_announcement():
    announcement = Announcement(
        title=request.form.get("title"),
        message=request.form.get("message"),
        sender=request.form.get("sender")
    )
    db.session.add(announcement)
    db.session.commit()
    return redirect("/announcements")


@app.route("/announcements")
def announcements():
    return render_template("announcements.html", announcements=Announcement.query.all())


@app.route("/send-message", methods=["POST"])
def send_message():
    chat = ChatMessage(
        sender=request.form.get("sender"),
        receiver=request.form.get("receiver"),
        message=request.form.get("message")
    )
    db.session.add(chat)
    db.session.commit()
    return redirect("/messages")


@app.route("/messages")
def messages():
    return render_template("messages.html", chats=ChatMessage.query.all())


# --- Requests ---
@app.route("/submit-tc-request", methods=["POST"])
def submit_tc_request():
    req = CertificateRequest(
        student_name=request.form.get("student_name"),
        roll_no=request.form.get("roll_no"),
        request_type="TC",
        status="Pending"
    )
    db.session.add(req)
    db.session.commit()
    return redirect("/my-requests")

@app.route("/add-new-admin", methods=["GET", "POST"])
def add_new_admin():
    if request.method == "POST":
        # Get data from the form
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        # Hash the password for security
        hashed_pw = generate_password_hash(password)

        # Create and save the new admin
        new_admin = Admin(name=name, email=email, password=hashed_pw)
        db.session.add(new_admin)
        db.session.commit()

        return redirect("/admin") # Send them back to the admin dashboard

    # If it's a GET request, show the form
    return render_template("add_admin.html")

@app.route("/submit-migration-request", methods=["POST"])
def submit_migration_request():
    req = CertificateRequest(
        student_name=request.form.get("student_name"),
        roll_no=request.form.get("roll_no"),
        request_type="Migration",
        status="Pending"
    )
    db.session.add(req)
    db.session.commit()
    return redirect("/my-requests")


@app.route("/my-requests")
def my_requests():
    return render_template("my_requests.html", requests=CertificateRequest.query.all())


@app.route("/certificate-requests")
def certificate_requests():
    return render_template("certificate_requests.html", requests=CertificateRequest.query.all())


@app.route("/approve-request/<int:id>")
def approve_request(id):
    req = CertificateRequest.query.get(id)
    if req:
        req.status = "Approved"
        db.session.commit()
    return redirect("/certificate-requests")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)