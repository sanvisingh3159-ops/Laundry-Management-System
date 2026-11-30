from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "preview-key"      # needed for flash messages

# Sample orders, used only for the preview
SAMPLE_ORDERS = {
    "LMS1001": "Completed",
    "LMS1002": "In Progress",
    "LMS1003": "Pending",
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        flash("Booking received! (preview mode, not saved)")
        return redirect(url_for("booking"))
    return render_template("booking.html")

@app.route("/tracking", methods=["GET", "POST"])
def tracking():
    if request.method == "POST":
        order_id = request.form["order_id"].strip().upper()
        status = SAMPLE_ORDERS.get(order_id)
        order = {"id": order_id, "status": status} if status else None
        return render_template("tracking.html", order=order, searched=True)
    return render_template("tracking.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        flash("Login submitted (preview mode, nothing is checked)")
        return redirect(url_for("login"))
    return render_template("login.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

if __name__ == "__main__":
    app.run(debug=True)