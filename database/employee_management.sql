-- ==============================================================
--  EMPLOYEE MANAGEMENT SYSTEM (EMS)
--  database/employee_management.sql
-- --------------------------------------------------------------
--  This ONE file creates the whole database:
--    1. the database  `employee_management`
--    2. all 9 tables with keys and relationships
--    3. sample (dummy) data so the app is not empty
--
--  It runs automatically the first time the MySQL Docker
--  container starts (see docker-compose.yml).
--
--  You can also run it by hand in MySQL Workbench:
--     File > Open SQL Script > employee_management.sql > Run
--
--  ALL DATA IS FAKE - created only for learning.
-- ==============================================================

CREATE DATABASE IF NOT EXISTS employee_management
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE employee_management;

-- Drop tables in the correct order (children first, then parents).
DROP TABLE IF EXISTS ticket_comments;
DROP TABLE IF EXISTS support_tickets;
DROP TABLE IF EXISTS application_logs;
DROP TABLE IF EXISTS salaries;
DROP TABLE IF EXISTS leaves;
DROP TABLE IF EXISTS attendance;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;
DROP TABLE IF EXISTS users;

-- --------------------------------------------------------------
-- 1. USERS  (login accounts for the admin panel)
-- --------------------------------------------------------------
CREATE TABLE users (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    username        VARCHAR(50)  NOT NULL UNIQUE,
    password_hash   VARCHAR(255) NOT NULL,           -- hashed, NEVER plain text
    full_name       VARCHAR(100) NOT NULL,
    role            VARCHAR(20)  NOT NULL DEFAULT 'Admin',
    status          VARCHAR(20)  NOT NULL DEFAULT 'Active',
    failed_attempts INT          NOT NULL DEFAULT 0,
    last_login      DATETIME     NULL,
    created_at      TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 2. DEPARTMENTS
-- --------------------------------------------------------------
CREATE TABLE departments (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    name       VARCHAR(100) NOT NULL UNIQUE,
    head       VARCHAR(100),
    created_at DATE
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 3. EMPLOYEES
-- --------------------------------------------------------------
CREATE TABLE employees (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    emp_code      VARCHAR(20)  NOT NULL UNIQUE,
    name          VARCHAR(100) NOT NULL,
    email         VARCHAR(120) NOT NULL,
    phone         VARCHAR(20),
    gender        VARCHAR(10),
    address       VARCHAR(255),
    department_id INT,
    designation   VARCHAR(100),
    joining_date  DATE,
    salary        DECIMAL(12,2) DEFAULT 0,
    status        VARCHAR(20)  DEFAULT 'Active',
    created_at    TIMESTAMP    DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_employee_department
        FOREIGN KEY (department_id) REFERENCES departments(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 4. ATTENDANCE
-- --------------------------------------------------------------
CREATE TABLE attendance (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    emp_id     INT NOT NULL,
    date       DATE NOT NULL,
    status     VARCHAR(20) NOT NULL,     -- Present / Absent / Half Day / Work From Home
    check_in   TIME NULL,
    check_out  TIME NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_attendance_emp_date (emp_id, date),
    CONSTRAINT fk_attendance_employee
        FOREIGN KEY (emp_id) REFERENCES employees(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 5. LEAVES
-- --------------------------------------------------------------
CREATE TABLE leaves (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    emp_id      INT NOT NULL,
    leave_type  VARCHAR(30) NOT NULL,    -- Casual / Sick / Earned / Unpaid
    start_date  DATE NOT NULL,
    end_date    DATE NOT NULL,
    days        INT DEFAULT 1,
    reason      VARCHAR(255),
    status      VARCHAR(20) DEFAULT 'Pending',   -- Pending / Approved / Rejected
    applied_on  DATE,
    approved_by VARCHAR(100),
    CONSTRAINT fk_leave_employee
        FOREIGN KEY (emp_id) REFERENCES employees(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 6. SALARIES
-- --------------------------------------------------------------
CREATE TABLE salaries (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    emp_id     INT NOT NULL,
    month      VARCHAR(20) NOT NULL,     -- e.g. 'Dec 2026'
    basic      DECIMAL(12,2) DEFAULT 0,
    allowances DECIMAL(12,2) DEFAULT 0,
    deductions DECIMAL(12,2) DEFAULT 0,
    net_salary DECIMAL(12,2) DEFAULT 0,  -- basic + allowances - deductions
    status     VARCHAR(20) DEFAULT 'Pending',    -- Paid / Pending
    CONSTRAINT fk_salary_employee
        FOREIGN KEY (emp_id) REFERENCES employees(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 7. SUPPORT TICKETS
-- --------------------------------------------------------------
CREATE TABLE support_tickets (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    ticket_no     VARCHAR(20) NOT NULL UNIQUE,
    subject       VARCHAR(150) NOT NULL,
    description   TEXT,
    priority      VARCHAR(20) DEFAULT 'Medium',   -- Critical/High/Medium/Low
    assigned_team VARCHAR(50),
    status        VARCHAR(20) DEFAULT 'Open',     -- Open/Assigned/In Progress/Pending/Resolved/Closed
    created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
    due_at        DATETIME NULL,
    sla_status    VARCHAR(20) DEFAULT 'Within SLA',
    root_cause    TEXT,
    resolution    TEXT,
    created_by    INT NULL,
    CONSTRAINT fk_ticket_user
        FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 8. TICKET COMMENTS
-- --------------------------------------------------------------
CREATE TABLE ticket_comments (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    ticket_id  INT NOT NULL,
    author     VARCHAR(100),
    comment    TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_comment_ticket
        FOREIGN KEY (ticket_id) REFERENCES support_tickets(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- --------------------------------------------------------------
-- 9. APPLICATION LOGS
-- --------------------------------------------------------------
CREATE TABLE application_logs (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    log_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    level    VARCHAR(10) NOT NULL,      -- INFO / WARNING / ERROR
    module   VARCHAR(50),
    message  VARCHAR(500)
) ENGINE=InnoDB;


-- ==============================================================
--  SAMPLE DATA  (all fake)
-- ==============================================================

-- ---- Users ---------------------------------------------------
-- Default login  ->  username: admin   password: admin123
INSERT INTO users (username, password_hash, full_name, role) VALUES
('admin', 'scrypt:32768:8:1$7PhS2j99yBItk0T2$44d83583774af2387d91a81df6698f1a7cade260e9e5e285d05ae0cfc1143616e95dbfb1a3085ee4aeb4482d15bb27fc172d08cf791b4d2ec60d22cf82ecae47', 'System Administrator', 'Admin');

-- ---- Departments ---------------------------------------------
INSERT INTO departments (id, name, head, created_at) VALUES
(1, 'Human Resources',        'Aarav Sharma', '2021-01-10'),
(2, 'Information Technology',  'Rohan Mehta',  '2021-01-10'),
(3, 'Finance',                 'Neha Verma',   '2021-02-05'),
(4, 'Sales',                   'Karan Singh',  '2021-03-18'),
(5, 'Marketing',               'Priya Nair',   '2021-04-22'),
(6, 'Operations',              'Vikram Rao',   '2021-06-01');

-- ---- Employees -----------------------------------------------
INSERT INTO employees
(emp_code, name, email, phone, gender, address, department_id, designation, joining_date, salary, status) VALUES
('EMP001', 'Aarav Sharma', 'aarav.sharma@company.com', '9876500011', 'Male',   '12 MG Road, Mumbai',          1, 'HR Manager',               '2021-02-01', 85000,  'Active'),
('EMP002', 'Diya Patel',   'diya.patel@company.com',   '9876500022', 'Female', '45 SG Highway, Ahmedabad',    2, 'Senior Software Engineer',  '2021-05-14', 110000, 'Active'),
('EMP003', 'Rohan Mehta',  'rohan.mehta@company.com',  '9876500033', 'Male',   '88 Ring Road, Surat',         2, 'IT Lead',                   '2021-01-20', 125000, 'Active'),
('EMP004', 'Neha Verma',   'neha.verma@company.com',   '9876500044', 'Female', '7 Park Street, Kolkata',      3, 'Finance Manager',           '2021-07-11', 95000,  'Active'),
('EMP005', 'Karan Singh',  'karan.singh@company.com',  '9876500055', 'Male',   '21 Sector 18, Noida',         4, 'Sales Executive',           '2022-02-18', 55000,  'Active'),
('EMP006', 'Priya Nair',   'priya.nair@company.com',   '9876500066', 'Female', '9 Marine Drive, Kochi',       5, 'Marketing Lead',            '2022-04-02', 78000,  'Active'),
('EMP007', 'Vikram Rao',   'vikram.rao@company.com',   '9876500077', 'Male',   '5 Banjara Hills, Hyderabad',  6, 'Operations Manager',        '2022-06-25', 88000,  'Inactive'),
('EMP008', 'Ananya Iyer',  'ananya.iyer@company.com',  '9876500088', 'Female', '33 Anna Salai, Chennai',      2, 'Software Engineer',         '2023-01-09', 68000,  'Active'),
('EMP009', 'Arjun Desai',  'arjun.desai@company.com',  '9876500099', 'Male',   '14 FC Road, Pune',            4, 'Sales Manager',             '2023-03-16', 82000,  'Active'),
('EMP010', 'Meera Joshi',  'meera.joshi@company.com',  '9876500100', 'Female', '6 Civil Lines, Jaipur',       1, 'HR Executive',              '2023-08-21', 48000,  'Active'),
('EMP011', 'Sahil Kumar',  'sahil.kumar@company.com',  '9876500111', 'Male',   '19 Salt Lake, Kolkata',       6, 'Operations Executive',      '2024-02-12', 42000,  'Inactive'),
('EMP012', 'Ishita Bose',  'ishita.bose@company.com',  '9876500122', 'Female', '27 Brigade Road, Bengaluru',  5, 'Content Strategist',        '2024-07-01', 56000,  'Active');

-- ---- Attendance (today and yesterday so the dashboard has data) ----
INSERT INTO attendance (emp_id, date, status, check_in, check_out) VALUES
(1,  CURDATE(),                          'Present',        '09:05:00', '18:10:00'),
(2,  CURDATE(),                          'Present',        '09:12:00', '18:30:00'),
(3,  CURDATE(),                          'Work From Home', '09:30:00', '18:05:00'),
(4,  CURDATE(),                          'Present',        '08:58:00', '17:55:00'),
(5,  CURDATE(),                          'Half Day',       '09:20:00', '13:00:00'),
(6,  CURDATE(),                          'Absent',          NULL,      NULL),
(8,  CURDATE(),                          'Present',        '09:02:00', '18:15:00'),
(9,  CURDATE(),                          'Present',        '09:45:00', '18:40:00'),
(1,  CURDATE() - INTERVAL 1 DAY,         'Present',        '09:08:00', '18:00:00'),
(2,  CURDATE() - INTERVAL 1 DAY,         'Work From Home', '10:00:00', '18:20:00'),
(3,  CURDATE() - INTERVAL 1 DAY,         'Present',        '09:00:00', '18:05:00'),
(10, CURDATE() - INTERVAL 1 DAY,         'Present',        '09:15:00', '17:50:00'),
(1,  CURDATE() - INTERVAL 2 DAY,         'Present',        '09:10:00', '18:12:00'),
(2,  CURDATE() - INTERVAL 2 DAY,         'Present',        '09:05:00', '18:00:00'),
(3,  CURDATE() - INTERVAL 2 DAY,         'Absent',          NULL,      NULL);

-- ---- Leaves --------------------------------------------------
INSERT INTO leaves (emp_id, leave_type, start_date, end_date, days, reason, status, applied_on, approved_by) VALUES
(5,  'Sick Leave',   CURDATE() + INTERVAL 3 DAY,  CURDATE() + INTERVAL 4 DAY,  2, 'Fever and cold',      'Pending',  CURDATE() - INTERVAL 1 DAY, NULL),
(2,  'Casual Leave', CURDATE() + INTERVAL 6 DAY,  CURDATE() + INTERVAL 7 DAY,  2, 'Family function',     'Approved', CURDATE() - INTERVAL 5 DAY, 'System Administrator'),
(12, 'Earned Leave', CURDATE() + INTERVAL 12 DAY, CURDATE() + INTERVAL 14 DAY, 3, 'Personal travel',     'Pending',  CURDATE() - INTERVAL 2 DAY, NULL),
(6,  'Sick Leave',   CURDATE() - INTERVAL 9 DAY,  CURDATE() - INTERVAL 8 DAY,  2, 'Medical check-up',    'Approved', CURDATE() - INTERVAL 12 DAY,'System Administrator'),
(9,  'Casual Leave', CURDATE() - INTERVAL 6 DAY,  CURDATE() - INTERVAL 6 DAY,  1, 'Personal work',       'Rejected', CURDATE() - INTERVAL 10 DAY,'System Administrator'),
(10, 'Casual Leave', CURDATE() + INTERVAL 10 DAY, CURDATE() + INTERVAL 11 DAY, 2, 'Family event',        'Pending',  CURDATE() - INTERVAL 3 DAY, NULL),
(8,  'Earned Leave', '2026-11-20',                '2026-11-24',                5, 'Vacation',            'Approved', '2026-11-10',               'System Administrator');

-- ---- Salaries: EVERY employee x the last 4 months -------------
-- Generated from each employee's salary so the "full salary report"
-- always contains ALL employees and ALL months. DATE_SUB keeps the
-- months current whenever this file is run.
INSERT INTO salaries (emp_id, month, basic, allowances, deductions, net_salary, status)
SELECT
    e.id,
    DATE_FORMAT(DATE_SUB(CURDATE(), INTERVAL m.ago MONTH), '%b %Y') AS month,
    ROUND(e.salary * 0.70)   AS basic,
    ROUND(e.salary * 0.30)   AS allowances,
    ROUND(e.salary * 0.08)   AS deductions,
    ROUND(e.salary * 0.92)   AS net_salary,
    CASE WHEN m.ago = 0 AND e.id % 3 = 0 THEN 'Pending' ELSE 'Paid' END AS status
FROM employees e
CROSS JOIN (SELECT 0 AS ago UNION ALL SELECT 1 UNION ALL SELECT 2 UNION ALL SELECT 3) m;

-- ---- Support tickets -----------------------------------------
INSERT INTO support_tickets
(ticket_no, subject, description, priority, assigned_team, status, created_at, due_at, sla_status, root_cause, resolution, created_by) VALUES
('TKT-1001', 'Employee login failure', 'Employee EMP002 unable to login to the portal. Password reset also not working.', 'High', 'Application Support', 'In Progress', NOW() - INTERVAL 1 DAY, NOW() + INTERVAL 6 HOUR, 'Within SLA', 'Account locked after 5 failed attempts.', 'Unlocked the account and reset password.', 1),
('TKT-1002', 'Employee record not found', 'New joiner EMP013 does not appear in the employee list.', 'Medium', 'Database Team', 'Assigned', NOW() - INTERVAL 1 DAY, NOW() + INTERVAL 1 DAY, 'Within SLA', 'Record insert failed due to missing department foreign key.', 'Pending investigation.', 1),
('TKT-1003', 'Attendance not updating', 'Attendance marked yesterday does not reflect on the dashboard.', 'High', 'Application Support', 'Open', NOW() - INTERVAL 5 HOUR, NOW() + INTERVAL 3 HOUR, 'At Risk', 'Cache not refreshed after attendance insert.', 'Pending investigation.', 1),
('TKT-1004', 'Database connection failure', 'Application shows connection refused error intermittently.', 'Critical', 'Infrastructure', 'Resolved', NOW() - INTERVAL 2 DAY, NOW() - INTERVAL 1 DAY, 'Met', 'MySQL max_connections limit reached during peak load.', 'Increased max_connections and added connection pooling.', 1),
('TKT-1005', 'Excel import error', 'Bulk employee upload fails with invalid file format.', 'Medium', 'Application Support', 'Pending', NOW() - INTERVAL 3 DAY, NOW() - INTERVAL 6 HOUR, 'Breached', 'Uploaded file was .xls instead of .xlsx.', 'Advised user to save as .xlsx and retry.', 1),
('TKT-1006', 'Dashboard not loading', 'Dashboard blank for all users since morning.', 'Critical', 'Infrastructure', 'Closed', NOW() - INTERVAL 4 DAY, NOW() - INTERVAL 4 DAY + INTERVAL 4 HOUR, 'Met', 'Backend service crashed due to memory leak.', 'Service restarted and memory leak patched.', 1),
('TKT-1007', 'API returning 500 error', '/api/employees returns internal server error.', 'High', 'Development', 'In Progress', NOW() - INTERVAL 2 HOUR, NOW() + INTERVAL 6 HOUR, 'Within SLA', 'Null value in department column breaking JSON serialisation.', 'Pending code fix.', 1),
('TKT-1008', 'Salary report mismatch', 'Net salary in report differs from payroll system.', 'Low', 'Database Team', 'Open', NOW() - INTERVAL 1 HOUR, NOW() + INTERVAL 3 DAY, 'Within SLA', 'Under investigation.', 'Pending investigation.', 1);

-- ---- Ticket comments -----------------------------------------
INSERT INTO ticket_comments (ticket_id, author, comment) VALUES
(1, 'System Administrator', 'Ticket created from the support desk.'),
(1, 'Application Support',  'Verified the account is locked. Proceeding with unlock.'),
(3, 'Application Support',  'Investigating cache refresh job.'),
(4, 'Infrastructure',       'Root cause identified. Connection pool added and deployed.');

-- ---- Application logs ----------------------------------------
INSERT INTO application_logs (level, module, message) VALUES
('INFO',    'System',     'Application started successfully'),
('INFO',    'Database',   'Connection pool created'),
('ERROR',   'Auth',       'Employee EMP002 account locked after 5 failed login attempts'),
('INFO',    'Auth',       'Admin login successful'),
('WARNING', 'Database',   'Slow query detected: SELECT * FROM attendance (1.9s)'),
('ERROR',   'API',        'GET /api/employees returned 500 - null department value'),
('INFO',    'Excel',      'Export employees spreadsheet generated'),
('ERROR',   'Excel',      'Import failed: duplicate employee ID EMP005 in uploaded file'),
('WARNING', 'Database',   'Connection pool usage at 85%'),
('INFO',    'System',     'Database backup completed successfully');

-- ==============================================================
--  Done. Default admin login ->  admin / admin123
-- ==============================================================
