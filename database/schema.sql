-- ==========================================
-- QUEUELESS AI DATABASE SCHEMA
-- ==========================================

-- Patients Table
CREATE TABLE IF NOT EXISTS patients (
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Departments Table
CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    department_name TEXT NOT NULL,
    type TEXT NOT NULL,
    average_time INTEGER NOT NULL,
    queue_prefix TEXT NOT NULL
);

-- Appointments Table
CREATE TABLE IF NOT EXISTS appointments (
    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    department_id INTEGER,
    appointment_date DATE,
    appointment_time TIME,
    appointment_type TEXT,
    doctor_name TEXT,
    status TEXT DEFAULT 'Scheduled',

    FOREIGN KEY(patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY(department_id) REFERENCES departments(department_id)
);

-- Queue Table
CREATE TABLE IF NOT EXISTS queue (
    queue_id INTEGER PRIMARY KEY AUTOINCREMENT,
    appointment_id INTEGER,
    department_id INTEGER,
    queue_number TEXT,
    joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'Waiting',

    FOREIGN KEY(appointment_id) REFERENCES appointments(appointment_id),
    FOREIGN KEY(department_id) REFERENCES departments(department_id)
);

