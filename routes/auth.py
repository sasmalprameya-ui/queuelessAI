import random
import sqlite3

from flask import Blueprint, render_template, request, redirect, session, current_app

auth_bp = Blueprint("auth", __name__)


def get_db():
    return sqlite3.connect(current_app.config["DATABASE"])


@auth_bp.route("/send-otp", methods=["POST"])
def send_otp():

    print("SEND OTP ROUTE CALLED")

    phone = request.form["phone"]

    otp = "123456"

    session["otp"] = otp

    return jsonify({
    "success": True,
    "otp": otp
})

@auth_bp.route("/verify-otp", methods=["POST"])
def verify_otp():

    name = request.form["fullname"]
    phone = request.form["phone"]
    entered_otp = request.form["phoneotp"]

    #if entered_otp != session.get("otp"):
      #  return "Invalid OTP"

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT patient_id FROM patients WHERE phone=?",
        (phone,)
    )

    patient = cursor.fetchone()

    if patient is None:
        cursor.execute(
            """
            INSERT INTO patients(name, phone)
            VALUES (?, ?)
            """,
            (name, phone)
        )

        conn.commit()

        cursor.execute(
            "SELECT patient_id FROM patients WHERE phone=?",
            (phone,)
        )

        patient = cursor.fetchone()

    session["patient_id"] = patient[0]

    conn.close()

    return redirect("/dashboard")