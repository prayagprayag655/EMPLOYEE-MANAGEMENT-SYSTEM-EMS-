"""
=============================================================
 EMPLOYEE MANAGEMENT SYSTEM (EMS)
 app.py  -  Main Flask application
-------------------------------------------------------------
 PHASE 1: Frontend design + project setup.

 In this phase we ONLY serve the HTML pages with sample
 (dummy) data kept inside this file, so you can preview the
 full user interface. In later phases we replace the sample
 data with real MySQL queries, one module at a time.
=============================================================
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)

# Secret key is needed for sessions / flash messages.
# In Phase 2 this will be loaded from an environment variable.
app.secret_key = "ems-demo-secret-key-change-me"


# =============================================================
# SAMPLE / DUMMY DATA  (all fake - never real employee data)
# =============================================================

DEPARTMENTS = [
    {"id": 1, "name": "Human Resources", "head": "Aarav Sharma", "employee_count": 3, "created": "2021-01-10"},
    {"id": 2, "name": "Information Technology", "head": "Rohan Mehta", "employee_count": 5, "created": "2021-01-10"},
    {"id": 3, "name": "Finance", "head": "Neha Verma", "employee_count": 2, "created": "2021-02-05"},
    {"id": 4, "name": "Sales", "head": "Karan Singh", "employee_count": 2, "created": "2021-03-18"},
    {"id": 5, "name": "Marketing", "head": "Priya Nair", "employee_count": 2, "created": "2021-04-22"},
    {"id": 6, "name": "Operations", "head": "Vikram Rao", "employee_count": 2, "created": "2021-06-01"},
]

EMPLOYEES = [
    {"id": 1, "code": "EMP001", "name": "Aarav Sharma", "email": "aarav.sharma@company.com", "phone": "9876500011", "gender": "Male", "address": "12 MG Road, Mumbai", "department": "Human Resources", "designation": "HR Manager", "joining_date": "2021-02-01", "salary": 85000, "status": "Active"},
    {"id": 2, "code": "EMP002", "name": "Diya Patel", "email": "diya.patel@company.com", "phone": "9876500022", "gender": "Female", "address": "45 SG Highway, Ahmedabad", "department": "Information Technology", "designation": "Senior Software Engineer", "joining_date": "2021-05-14", "salary": 110000, "status": "Active"},
    {"id": 3, "code": "EMP003", "name": "Rohan Mehta", "email": "rohan.mehta@company.com", "phone": "9876500033", "gender": "Male", "address": "88 Ring Road, Surat", "department": "Information Technology", "designation": "IT Lead", "joining_date": "2021-01-20", "salary": 125000, "status": "Active"},
    {"id": 4, "code": "EMP004", "name": "Neha Verma", "email": "neha.verma@company.com", "phone": "9876500044", "gender": "Female", "address": "7 Park Street, Kolkata", "department": "Finance", "designation": "Finance Manager", "joining_date": "2021-07-11", "salary": 95000, "status": "Active"},
    {"id": 5, "code": "EMP005", "name": "Karan Singh", "email": "karan.singh@company.com", "phone": "9876500055", "gender": "Male", "address": "21 Sector 18, Noida", "department": "Sales", "designation": "Sales Executive", "joining_date": "2022-02-18", "salary": 55000, "status": "Active"},
    {"id": 6, "code": "EMP006", "name": "Priya Nair", "email": "priya.nair@company.com", "phone": "9876500066", "gender": "Female", "address": "9 Marine Drive, Kochi", "department": "Marketing", "designation": "Marketing Lead", "joining_date": "2022-04-02", "salary": 78000, "status": "Active"},
    {"id": 7, "code": "EMP007", "name": "Vikram Rao", "email": "vikram.rao@company.com", "phone": "9876500077", "gender": "Male", "address": "5 Banjara Hills, Hyderabad", "department": "Operations", "designation": "Operations Manager", "joining_date": "2022-06-25", "salary": 88000, "status": "Inactive"},
    {"id": 8, "code": "EMP008", "name": "Ananya Iyer", "email": "ananya.iyer@company.com", "phone": "9876500088", "gender": "Female", "address": "33 Anna Salai, Chennai", "department": "Information Technology", "designation": "Software Engineer", "joining_date": "2023-01-09", "salary": 68000, "status": "Active"},
    {"id": 9, "code": "EMP009", "name": "Arjun Desai", "email": "arjun.desai@company.com", "phone": "9876500099", "gender": "Male", "address": "14 FC Road, Pune", "department": "Sales", "designation": "Sales Manager", "joining_date": "2023-03-16", "salary": 82000, "status": "Active"},
    {"id": 10, "code": "EMP010", "name": "Meera Joshi", "email": "meera.joshi@company.com", "phone": "9876500100", "gender": "Female", "address": "6 Civil Lines, Jaipur", "department": "Human Resources", "designation": "HR Executive", "joining_date": "2023-08-21", "salary": 48000, "status": "Active"},
    {"id": 11, "code": "EMP011", "name": "Sahil Kumar", "email": "sahil.kumar@company.com", "phone": "9876500111", "gender": "Male", "address": "19 Salt Lake, Kolkata", "department": "Operations", "designation": "Operations Executive", "joining_date": "2024-02-12", "salary": 42000, "status": "Inactive"},
    {"id": 12, "code": "EMP012", "name": "Ishita Bose", "email": "ishita.bose@company.com", "phone": "9876500122", "gender": "Female", "address": "27 Brigade Road, Bengaluru", "department": "Marketing", "designation": "Content Strategist", "joining_date": "2024-07-01", "salary": 56000, "status": "Active"},
]

ATTENDANCE = [
    {"id": 1, "emp_code": "EMP001", "emp_name": "Aarav Sharma", "department": "Human Resources", "date": "2026-12-15", "status": "Present", "check_in": "09:05", "check_out": "18:10"},
    {"id": 2, "emp_code": "EMP002", "emp_name": "Diya Patel", "department": "Information Technology", "date": "2026-12-15", "status": "Present", "check_in": "09:12", "check_out": "18:30"},
    {"id": 3, "emp_code": "EMP003", "emp_name": "Rohan Mehta", "department": "Information Technology", "date": "2026-12-15", "status": "Work From Home", "check_in": "09:30", "check_out": "18:05"},
    {"id": 4, "emp_code": "EMP004", "emp_name": "Neha Verma", "department": "Finance", "date": "2026-12-15", "status": "Present", "check_in": "08:58", "check_out": "17:55"},
    {"id": 5, "emp_code": "EMP005", "emp_name": "Karan Singh", "department": "Sales", "date": "2026-12-15", "status": "Half Day", "check_in": "09:20", "check_out": "13:00"},
    {"id": 6, "emp_code": "EMP006", "emp_name": "Priya Nair", "department": "Marketing", "date": "2026-12-15", "status": "Absent", "check_in": "-", "check_out": "-"},
    {"id": 7, "emp_code": "EMP008", "emp_name": "Ananya Iyer", "department": "Information Technology", "date": "2026-12-15", "status": "Present", "check_in": "09:02", "check_out": "18:15"},
    {"id": 8, "emp_code": "EMP009", "emp_name": "Arjun Desai", "department": "Sales", "date": "2026-12-15", "status": "Present", "check_in": "09:45", "check_out": "18:40"},
    {"id": 9, "emp_code": "EMP010", "emp_name": "Meera Joshi", "department": "Human Resources", "date": "2026-12-14", "status": "Present", "check_in": "09:08", "check_out": "18:00"},
    {"id": 10, "emp_code": "EMP012", "emp_name": "Ishita Bose", "department": "Marketing", "date": "2026-12-14", "status": "Work From Home", "check_in": "10:00", "check_out": "18:20"},
]

LEAVES = [
    {"id": 1, "emp_code": "EMP005", "emp_name": "Karan Singh", "type": "Sick Leave", "start_date": "2026-12-18", "end_date": "2026-12-19", "days": 2, "reason": "Fever and cold", "status": "Pending", "applied_on": "2026-12-14"},
    {"id": 2, "emp_code": "EMP002", "emp_name": "Diya Patel", "type": "Casual Leave", "start_date": "2026-12-22", "end_date": "2026-12-23", "days": 2, "reason": "Family function", "status": "Approved", "applied_on": "2026-12-10"},
    {"id": 3, "emp_code": "EMP012", "emp_name": "Ishita Bose", "type": "Earned Leave", "start_date": "2026-12-29", "end_date": "2026-12-31", "days": 3, "reason": "Personal travel", "status": "Pending", "applied_on": "2026-12-13"},
    {"id": 4, "emp_code": "EMP006", "emp_name": "Priya Nair", "type": "Sick Leave", "start_date": "2026-12-05", "end_date": "2026-12-06", "days": 2, "reason": "Medical check-up", "status": "Approved", "applied_on": "2026-12-01"},
    {"id": 5, "emp_code": "EMP009", "emp_name": "Arjun Desai", "type": "Casual Leave", "start_date": "2026-12-08", "end_date": "2026-12-08", "days": 1, "reason": "Personal work", "status": "Rejected", "applied_on": "2026-12-04"},
    {"id": 6, "emp_code": "EMP010", "emp_name": "Meera Joshi", "type": "Casual Leave", "start_date": "2026-12-26", "end_date": "2026-12-27", "days": 2, "reason": "Family event", "status": "Pending", "applied_on": "2026-12-12"},
    {"id": 7, "emp_code": "EMP008", "emp_name": "Ananya Iyer", "type": "Earned Leave", "start_date": "2026-11-20", "end_date": "2026-11-24", "days": 5, "reason": "Vacation", "status": "Approved", "applied_on": "2026-11-10"},
]

SALARIES = [
    {"id": 1, "emp_code": "EMP001", "emp_name": "Aarav Sharma", "department": "Human Resources", "month": "Dec 2026", "basic": 60000, "allowances": 25000, "deductions": 5000, "net": 80000, "status": "Paid"},
    {"id": 2, "emp_code": "EMP002", "emp_name": "Diya Patel", "department": "Information Technology", "month": "Dec 2026", "basic": 80000, "allowances": 30000, "deductions": 8000, "net": 102000, "status": "Paid"},
    {"id": 3, "emp_code": "EMP003", "emp_name": "Rohan Mehta", "department": "Information Technology", "month": "Dec 2026", "basic": 90000, "allowances": 35000, "deductions": 10000, "net": 115000, "status": "Paid"},
    {"id": 4, "emp_code": "EMP004", "emp_name": "Neha Verma", "department": "Finance", "month": "Dec 2026", "basic": 70000, "allowances": 25000, "deductions": 6000, "net": 89000, "status": "Pending"},
    {"id": 5, "emp_code": "EMP005", "emp_name": "Karan Singh", "department": "Sales", "month": "Dec 2026", "basic": 40000, "allowances": 15000, "deductions": 3000, "net": 52000, "status": "Paid"},
    {"id": 6, "emp_code": "EMP006", "emp_name": "Priya Nair", "department": "Marketing", "month": "Dec 2026", "basic": 58000, "allowances": 20000, "deductions": 5000, "net": 73000, "status": "Pending"},
    {"id": 7, "emp_code": "EMP008", "emp_name": "Ananya Iyer", "department": "Information Technology", "month": "Dec 2026", "basic": 50000, "allowances": 18000, "deductions": 4000, "net": 64000, "status": "Paid"},
    {"id": 8, "emp_code": "EMP009", "emp_name": "Arjun Desai", "department": "Sales", "month": "Dec 2026", "basic": 60000, "allowances": 22000, "deductions": 5500, "net": 76500, "status": "Paid"},
    {"id": 9, "emp_code": "EMP010", "emp_name": "Meera Joshi", "department": "Human Resources", "month": "Dec 2026", "basic": 35000, "allowances": 13000, "deductions": 2500, "net": 45500, "status": "Paid"},
    {"id": 10, "emp_code": "EMP012", "emp_name": "Ishita Bose", "department": "Marketing", "month": "Dec 2026", "basic": 42000, "allowances": 14000, "deductions": 3200, "net": 52800, "status": "Pending"},
]

TICKETS = [
    {"id": 1, "ticket_no": "TKT-1001", "subject": "Employee login failure", "description": "Employee EMP002 unable to login to the portal. Password reset also not working.", "priority": "High", "assigned_team": "Application Support", "status": "In Progress", "created": "2026-12-14 09:15", "due": "2026-12-15 09:15", "sla_status": "Within SLA", "root_cause": "Account locked after 5 failed attempts.", "resolution": "Unlocked the account and reset password."},
    {"id": 2, "ticket_no": "TKT-1002", "subject": "Employee record not found", "description": "New joiner EMP013 does not appear in the employee list.", "priority": "Medium", "assigned_team": "Database Team", "status": "Assigned", "created": "2026-12-14 11:40", "due": "2026-12-16 11:40", "sla_status": "Within SLA", "root_cause": "Record insert failed due to missing department foreign key.", "resolution": "Pending investigation."},
    {"id": 3, "ticket_no": "TKT-1003", "subject": "Attendance not updating", "description": "Attendance marked on 14-Dec does not reflect on the dashboard.", "priority": "High", "assigned_team": "Application Support", "status": "Open", "created": "2026-12-14 15:20", "due": "2026-12-15 15:20", "sla_status": "At Risk", "root_cause": "Cache not refreshed after attendance insert.", "resolution": "Pending investigation."},
    {"id": 4, "ticket_no": "TKT-1004", "subject": "Database connection failure", "description": "Application shows 'connection refused' error intermittently.", "priority": "Critical", "assigned_team": "Infrastructure", "status": "Resolved", "created": "2026-12-13 08:05", "due": "2026-12-13 12:05", "sla_status": "Met", "root_cause": "MySQL max_connections limit reached during peak load.", "resolution": "Increased max_connections and added connection pooling."},
    {"id": 5, "ticket_no": "TKT-1005", "subject": "Excel import error", "description": "Bulk employee upload fails with 'invalid file format'.", "priority": "Medium", "assigned_team": "Application Support", "status": "Pending", "created": "2026-12-12 14:10", "due": "2026-12-15 14:10", "sla_status": "Breached", "root_cause": "Uploaded file was .xls instead of .xlsx.", "resolution": "Advised user to save as .xlsx and retry."},
    {"id": 6, "ticket_no": "TKT-1006", "subject": "Dashboard not loading", "description": "Dashboard blank for all users since morning.", "priority": "Critical", "assigned_team": "Infrastructure", "status": "Closed", "created": "2026-12-11 07:30", "due": "2026-12-11 11:30", "sla_status": "Met", "root_cause": "Backend service crashed due to memory leak.", "resolution": "Service restarted and memory leak patched."},
    {"id": 7, "ticket_no": "TKT-1007", "subject": "API returning 500 error", "description": "/api/employees returns internal server error.", "priority": "High", "assigned_team": "Development", "status": "In Progress", "created": "2026-12-14 16:45", "due": "2026-12-15 16:45", "sla_status": "Within SLA", "root_cause": "Null value in department column breaking JSON serialisation.", "resolution": "Pending code fix."},
    {"id": 8, "ticket_no": "TKT-1008", "subject": "Salary report mismatch", "description": "Net salary in report differs from payroll system.", "priority": "Low", "assigned_team": "Database Team", "status": "Open", "created": "2026-12-15 10:00", "due": "2026-12-18 10:00", "sla_status": "Within SLA", "root_cause": "Under investigation.", "resolution": "Pending investigation."},
]

SCENARIOS = [
    {"id": 1, "title": "Employee login failure", "description": "Employee cannot log in even with correct credentials.", "root_cause": "Account locked after multiple failed attempts or password expired.", "resolution": "Unlock account, verify user status in users table, reset password.", "team": "Application Support", "priority": "High"},
    {"id": 2, "title": "Employee record not found", "description": "Employee exists in HR sheet but not in the system.", "root_cause": "Insert query failed or department foreign key missing.", "resolution": "Check employees table, verify department_id exists, re-insert the record.", "team": "Database Team", "priority": "Medium"},
    {"id": 3, "title": "Attendance not updating", "description": "Marked attendance does not appear on the dashboard.", "root_cause": "Transaction not committed or dashboard cache not refreshed.", "resolution": "Verify attendance row in DB, commit transaction, clear cache.", "team": "Application Support", "priority": "High"},
    {"id": 4, "title": "Database connection failure", "description": "App throws connection refused / timeout errors.", "root_cause": "MySQL service down, wrong credentials, or max_connections reached.", "resolution": "Check MySQL service, verify DB config, increase connection limit.", "team": "Infrastructure", "priority": "Critical"},
    {"id": 5, "title": "Excel import error", "description": "Bulk upload fails with format or validation errors.", "root_cause": "Wrong file type, missing columns, or duplicate employee IDs.", "resolution": "Use .xlsx template, validate required columns, remove duplicates.", "team": "Application Support", "priority": "Medium"},
    {"id": 6, "title": "Dashboard not loading", "description": "Dashboard page is blank or very slow.", "root_cause": "Backend service down or a slow SQL query blocking the request.", "resolution": "Check app logs, restart service, optimise the query / add indexes.", "team": "Infrastructure", "priority": "Critical"},
    {"id": 7, "title": "API returning an error", "description": "REST API returns 500 internal server error.", "root_cause": "Unhandled exception while converting DB rows to JSON.", "resolution": "Read the stack trace in logs, handle null values, redeploy.", "team": "Development", "priority": "High"},
]

LOGS = [
    {"time": "2026-12-15 09:15:22", "level": "ERROR", "module": "Auth", "message": "Employee EMP002 account locked after 5 failed login attempts"},
    {"time": "2026-12-15 09:16:04", "level": "INFO", "module": "Auth", "message": "Admin login successful from 192.168.1.24"},
    {"time": "2026-12-15 09:30:11", "level": "INFO", "module": "Attendance", "message": "Attendance marked for 8 employees (2026-12-15)"},
    {"time": "2026-12-15 10:02:47", "level": "WARNING", "module": "Database", "message": "Slow query detected: SELECT * FROM attendance (1.9s)"},
    {"time": "2026-12-15 10:15:33", "level": "ERROR", "module": "API", "message": "GET /api/employees returned 500 - null department value"},
    {"time": "2026-12-15 10:20:01", "level": "INFO", "module": "Excel", "message": "Export employees.xlsx generated (12 records)"},
    {"time": "2026-12-15 11:05:19", "level": "INFO", "module": "Leave", "message": "Leave request approved for EMP002"},
    {"time": "2026-12-15 11:42:55", "level": "ERROR", "module": "Excel", "message": "Import failed: duplicate employee ID EMP005 in uploaded file"},
    {"time": "2026-12-15 12:10:08", "level": "INFO", "module": "System", "message": "Backup completed successfully"},
    {"time": "2026-12-15 12:30:44", "level": "WARNING", "module": "Database", "message": "Connection pool usage at 85%"},
]


# =============================================================
# ROUTES
# =============================================================

@app.route("/")
@app.route("/login", methods=["GET", "POST"])
def login():
    """PHASE 1: accept any username/password and open the dashboard.
       PHASE 2 will replace this with real MySQL-backed authentication."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not username or not password:
            flash("Please enter both username and password.", "danger")
            return redirect(url_for("login"))
        session["username"] = username
        session["role"] = "Administrator"
        flash("Login successful. Welcome to the EMS Portal (Phase 1 demo).", "success")
        return redirect(url_for("dashboard"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))


@app.route("/dashboard")
def dashboard():
    active = sum(1 for e in EMPLOYEES if e["status"] == "Active")
    inactive = sum(1 for e in EMPLOYEES if e["status"] == "Inactive")
    cards = {
        "total_employees": len(EMPLOYEES),
        "active_employees": active,
        "inactive_employees": inactive,
        "total_departments": len(DEPARTMENTS),
        "today_attendance": 108,
        "pending_leaves": sum(1 for l in LEAVES if l["status"] == "Pending"),
        "monthly_salary": sum(s["net"] for s in SALARIES),
    }
    chart_data = {
        "departments": {"labels": [d["name"] for d in DEPARTMENTS], "values": [d["employee_count"] for d in DEPARTMENTS]},
        "attendance": {"labels": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], "present": [112, 118, 115, 120, 116, 108], "absent": [8, 6, 9, 5, 7, 12]},
        "status": {"labels": ["Active", "Inactive", "On Leave"], "values": [active, inactive, 1]},
        "leaves": {"labels": ["Approved", "Pending", "Rejected"], "values": [3, 3, 1]},
    }
    return render_template("dashboard.html", cards=cards, chart_data=chart_data, recent_employees=EMPLOYEES[-5:][::-1])


@app.route("/employees")
def employees():
    return render_template("employees.html", employees=EMPLOYEES,
                           departments=["All"] + [d["name"] for d in DEPARTMENTS])


@app.route("/employees/add")
def add_employee():
    return render_template("add_employee.html", departments=DEPARTMENTS, employee=None)


@app.route("/employees/edit/<int:emp_id>")
def edit_employee(emp_id):
    emp = next((e for e in EMPLOYEES if e["id"] == emp_id), None)
    return render_template("add_employee.html", departments=DEPARTMENTS, employee=emp)


@app.route("/departments")
def departments():
    return render_template("departments.html", departments=DEPARTMENTS)


@app.route("/attendance")
def attendance():
    return render_template("attendance.html", attendance=ATTENDANCE, employees=EMPLOYEES)


@app.route("/leaves")
def leaves():
    return render_template("leaves.html", leaves=LEAVES, employees=EMPLOYEES)


@app.route("/salary")
def salary():
    return render_template("salary.html", salaries=SALARIES)


@app.route("/reports")
def reports():
    return render_template("reports.html", departments=DEPARTMENTS, employees=EMPLOYEES)


@app.route("/support")
def support():
    return render_template("support.html", tickets=TICKETS, scenarios=SCENARIOS)


@app.route("/monitoring")
def monitoring():
    stats = {
        "app_status": "Running",
        "db_status": "Connected",
        "api_status": "Healthy",
        "uptime": "12 days 4 hrs",
        "response_time": "142 ms",
        "error_count": sum(1 for l in LOGS if l["level"] == "ERROR"),
        "warning_count": sum(1 for l in LOGS if l["level"] == "WARNING"),
    }
    db_status = {
        "host": "localhost", "port": 3306, "database": "employee_management",
        "version": "MySQL 8.0", "tables": 9, "connected": True, "pool_used": "85%"
    }
    return render_template("monitoring.html", stats=stats, db_status=db_status, logs=LOGS)


# =============================================================
# RUN THE APP
# =============================================================
if __name__ == "__main__":
    print("=" * 55)
    print("  EMS Portal is starting (PHASE 1 - frontend preview)")
    print("  Open your browser at:  http://127.0.0.1:5000")
    print("=" * 55)
    app.run(debug=True)
