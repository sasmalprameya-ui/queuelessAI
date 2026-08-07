from flask import Blueprint, render_template, request
import sqlite3

queue_bp = Blueprint("queue", __name__)

@queue_bp.route("/queue")
def queue():

    appointment_id = request.args.get("appointment_id")

    conn = sqlite3.connect("database/hospital.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
SELECT
    appointments.*,
    departments.department_name,
    departments.type,
    departments.queue_prefix,
    departments.average_time
FROM appointments
JOIN departments
ON appointments.department_id = departments.department_id
WHERE appointments.appointment_id = ?
""", (appointment_id,))

    appointment = cursor.fetchone()

    department = appointment["department_name"]
    prefix = appointment["queue_prefix"]
    cursor.execute("""
SELECT COUNT(*)
FROM queue
WHERE department_id = ?
""", (appointment["department_id"],))

    count = cursor.fetchone()[0]
    people_ahead = count

    estimated_wait = people_ahead * appointment["average_time"]

    next_number = count + 1
    queue_number = f"{prefix}{next_number:03d}"

    print("Department:", department)
    print("Queue Prefix:", prefix)
    print("People already in queue:", count)
    print("Generated queue no.:",queue_number)
    print("Estimated Wait:", estimated_wait, "minutes")

    cursor.execute("""
SELECT queue_number
FROM queue
WHERE appointment_id = ?
""", (appointment["appointment_id"],))

    existing_queue = cursor.fetchone()

    if existing_queue:

       print("Patient already joined the queue.")
       print("Existing Queue Number:", existing_queue["queue_number"])

       queue_number = existing_queue["queue_number"]

    else:

        cursor.execute("""
    INSERT INTO queue (
        appointment_id,
        department_id,
        queue_number
    )
    VALUES (?, ?, ?)
    """, (
        appointment["appointment_id"],
        appointment["department_id"],
        queue_number
    ))

        conn.commit()

        cursor.execute("""
UPDATE appointments
SET status = 'Joined'
WHERE appointment_id = ?
""", (appointment["appointment_id"],))

        conn.commit()

        print("Queue entry inserted successfully!")

    cursor.execute("""
SELECT
    queue.queue_id,
    queue.queue_number,
    queue.status,
    appointments.appointment_time,
    appointments.appointment_type,
    departments.department_name,
    departments.average_time,

    (
    SELECT COUNT(*)
    FROM queue q2
    WHERE q2.department_id = queue.department_id
    AND q2.queue_id < queue.queue_id
) AS people_ahead
FROM queue
JOIN appointments
ON queue.appointment_id = appointments.appointment_id
JOIN departments
ON queue.department_id = departments.department_id
ORDER BY queue.queue_id
""")

    joined_queues = cursor.fetchall()

    print("\nToday's Journey")
    for q in joined_queues:
       print(
        q["department_name"],
        q["queue_number"],
        q["appointment_time"]
    )

    conn.close()

    return render_template(
    "queue.html",
    appointment=appointment,
    queue_number=queue_number,
    people_ahead=people_ahead,
    estimated_wait=estimated_wait,
    joined_queues=joined_queues
)