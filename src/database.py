import sqlite3
import os
from typing import List, Dict, Any, Optional

# Use absolute path for database to avoid CWD issues
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "leave_manager.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create employees table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('employee', 'manager')),
        leave_balance INTEGER DEFAULT 20
    )
    ''')
    
    # Create leave_requests table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS leave_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_id INTEGER NOT NULL,
        start_date TEXT NOT NULL,
        end_date TEXT NOT NULL,
        reason TEXT,
        status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'approved', 'rejected')),
        FOREIGN KEY (employee_id) REFERENCES employees (id)
    )
    ''')
    
    # Seed data if empty
    cursor.execute('SELECT count(*) FROM employees')
    if cursor.fetchone()[0] == 0:
        employees = [
            ('Aishwarya', 'manager', 20),
            ('Sahiht', 'employee', 20),
            ('Arun', 'employee', 15),
            ('Sameer', 'employee', 15),
            
        ]
        cursor.executemany('INSERT INTO employees (name, role, leave_balance) VALUES (?, ?, ?)', employees)
        print("Database seeded with initial data.")
    
    conn.commit()
    conn.close()

def get_employee_by_name(name: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    employee = conn.execute('SELECT * FROM employees WHERE name = ?', (name,)).fetchone()
    conn.close()
    return dict(employee) if employee else None

def get_employee_by_id(emp_id: int) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    employee = conn.execute('SELECT * FROM employees WHERE id = ?', (emp_id,)).fetchone()
    conn.close()
    return dict(employee) if employee else None

def create_leave_request(employee_id: int, start_date: str, end_date: str, reason: str) -> int:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO leave_requests (employee_id, start_date, end_date, reason) VALUES (?, ?, ?, ?)',
        (employee_id, start_date, end_date, reason)
    )
    req_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return req_id

def get_leave_requests(status: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    query = '''
        SELECT r.*, e.name as employee_name 
        FROM leave_requests r 
        JOIN employees e ON r.employee_id = e.id
    '''
    params = []
    if status:
        query += ' WHERE r.status = ?'
        params.append(status)
    
    requests = conn.execute(query, params).fetchall()
    conn.close()
    return [dict(row) for row in requests]

def update_leave_status(request_id: int, status: str) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get request details first to handle balance deduction if approved
    request = cursor.execute('SELECT * FROM leave_requests WHERE id = ?', (request_id,)).fetchone()
    if not request:
        conn.close()
        return False
        
    if status == 'approved' and request['status'] != 'approved':
        # Deduct balance (simplified logic: 1 day per request for now, or calculate days)
        # For simplicity in this basic version, let's assume 1 day or just track count. 
        # But better to just update status for now.
        pass

    cursor.execute('UPDATE leave_requests SET status = ? WHERE id = ?', (status, request_id))
    conn.commit()
    conn.close()
    return True

def get_all_employees() -> List[Dict[str, Any]]:
    conn = get_db_connection()
    employees = conn.execute('SELECT * FROM employees').fetchall()
    conn.close()
    return [dict(row) for row in employees]
