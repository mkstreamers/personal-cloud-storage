from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for login sessions

# Storage folder
UPLOAD_FOLDER = "cloud_storage"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Hardcoded login credentials (v0.1 only)
USERNAME = "mikun"
PASSWORD = "mk1234"


# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            return "Invalid credentials"

    return render_template("login.html")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    files = os.listdir(UPLOAD_FOLDER)
    return render_template("dashboard.html", files=files)


# ---------------- UPLOAD ----------------
@app.route("/upload", methods=["POST"])
def upload():
    if "user" not in session:
        return redirect(url_for("login"))

    file = request.files["file"]
    if file and file.filename != "":
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))

    return redirect(url_for("dashboard"))


# ---------------- DOWNLOAD ----------------
@app.route("/download/<filename>")
def download(filename):
    if "user" not in session:
        return redirect(url_for("login"))

    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)


# ---------------- DELETE ----------------
@app.route("/delete/<filename>")
def delete(filename):
    if "user" not in session:
        return redirect(url_for("login"))

    file_path = os.path.join(UPLOAD_FOLDER, filename)
    if os.path.exists(file_path):
        os.remove(file_path)

    return redirect(url_for("dashboard"))


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)