from flask import Flask, request, render_template, redirect, session
import os

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "ctf-development-secret"
)

FLAG = os.environ.get(
    "FLAG",
    "whitesec{!D0R_@cc3ss_#@ck}"
)

# Demo invoice database
# INTENTIONALLY VULNERABLE: invoice ownership is not checked.

invoices = {
    "1001": {
        "owner": "student",
        "customer": "Student",
        "amount": "₹2,500",
        "description": "College Course Fee"
    },

    "1002": {
        "owner": "admin",
        "customer": "Admin",
        "amount": "₹50,000",
        "description": "Confidential Company Invoice",
        "flag": FLAG
    }
}


@app.route("/")
def index():
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "student" and password == "student123":

            session["username"] = username

            return redirect("/dashboard")

        return "Invalid credentials", 401

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect("/login")

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


@app.route("/invoice/<invoice_id>")
def invoice(invoice_id):

    if "username" not in session:
        return redirect("/login")

    invoice_data = invoices.get(invoice_id)

    if not invoice_data:
        return "Invoice not found", 404

    # INTENTIONALLY VULNERABLE:
    # The application does not verify invoice ownership.

    return render_template(
        "invoice.html",
        invoice=invoice_data,
        invoice_id=invoice_id
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)