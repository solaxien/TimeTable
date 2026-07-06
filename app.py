from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    uploaded_file_name = None

    if request.method == "POST":
        file = request.files.get("excel_file")

        if file and file.filename:
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(file_path)
            uploaded_file_name = file.filename

    return render_template("upload.html", uploaded_file_name=uploaded_file_name)


@app.route("/constraints")
def constraints():
    return render_template("constraints.html")


@app.route("/preview")
def preview():
    sample_timetable = {
        "MONDAY": ["PS", "ASED", "OOPJ Lab", "OOPJ Lab", "Lunch", "OOPJ", "DL", "PS"],
        "TUESDAY": ["MADE", "PS", "DL", "OOPJ", "Lunch", "Minors", "Minors", "Minors"],
        "WEDNESDAY": ["DL Lab", "DL Lab", "PS", "PS", "Lunch", "University Electives", "University Electives", "ASED"],
        "THURSDAY": ["OOPJ", "DL", "ASED Lab", "ASED Lab", "Lunch", "Minors", "Minors", "Minors"],
        "FRIDAY": ["MADE Lab", "MADE Lab", "ASED", "OOPJ", "Lunch", "-", "-", "-"],
    }

    return render_template("preview.html", sample_timetable=sample_timetable)


@app.route("/conflicts")
def conflicts():
    sample_conflicts = [
        {
            "type": "Faculty Clash",
            "message": "Dr. Priya Nandihal is assigned to two classes on Monday 12:10-01:10."
        },
        {
            "type": "Room Clash",
            "message": "Room F101 is assigned to two sections on Tuesday 10:10-11:10."
        },
        {
            "type": "Hour Mismatch",
            "message": "Deep Learning requires 1L + 1T + 2P, but only 1L + 1P was assigned."
        }
    ]

    return render_template("conflicts.html", sample_conflicts=sample_conflicts)


if __name__ == "__main__":
    app.run(debug=True)