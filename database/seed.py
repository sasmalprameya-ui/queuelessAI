import sqlite3

conn = sqlite3.connect("database/hospital.db")
cursor = conn.cursor()

# Create tables
with open("database/schema.sql", "r") as f:
    cursor.executescript(f.read())

# Insert Departments
departments = [
    ("Cardiology", "Appointment", 20, "C"),
    ("Dermatology", "Appointment", 15, "D"),
    ("Blood Test", "Lab", 10, "L"),
    ("MRI Scan", "Lab", 60, "M")
]

cursor.executemany("""
  INSERT INTO departments (
    department_name,
    type,
    average_time,
    queue_prefix
)
VALUES (?, ?, ?, ?)
""", departments)

# Insert Dummy Patient
cursor.execute("""
INSERT INTO patients (name, phone)
VALUES (?, ?)
""", ("Test Patient", "9999999999"))

# Insert Dummy Appointments
appointments = [
    # Appointments
    (1, 1, "2026-07-31", "09:30", "Consultation", "Dr. Ashoke Sharma", "Scheduled"),  # Cardiology
    (1, 2, "2026-07-31", "11:00", "Consultation", "Dr. Rutuja Roy", "Scheduled"),  # Dermatology

    # Lab Tests
    (1, 3, "2026-07-31", "08:30", "Lab Test", "Central Laboratory", "Scheduled"),      # Blood Test
    (1, 4, "2026-07-31", "13:00", "Lab Test", "Radiology Department", "Scheduled"),      # MRI Scan
]

cursor.executemany("""
INSERT INTO appointments (
    patient_id,
    department_id,
    appointment_date,
    appointment_time,
    appointment_type,
    doctor_name,
    status
)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", appointments)

conn.commit()
conn.close()

print("Database initialized successfully!")