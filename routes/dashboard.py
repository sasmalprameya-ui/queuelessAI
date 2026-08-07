from flask import Blueprint, render_template
import sqlite3

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard")
def dashboard():

    print("Dashboard Blueprint Called")

    conn = sqlite3.connect("database/hospital.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("""
SELECT
    appointments.appointment_id,
    appointments.appointment_time,
    appointments.appointment_type,
    appointments.doctor_name,
    appointments.status,
    departments.department_name,
    departments.type
FROM appointments
JOIN departments
ON appointments.department_id = departments.department_id
ORDER BY appointments.appointment_time
""")

     

    appointments = cursor.fetchall()
    for appointment in appointments:
       print("Department:", appointment["department_name"])
       print("Time:", appointment["appointment_time"])
       print("Appointment ID:", appointment["appointment_id"])
    from datetime import datetime

    conn.close()

    return render_template(
        "dashboard.html",
        appointments=appointments
    )