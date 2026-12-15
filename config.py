"""
=============================================================
 EMPLOYEE MANAGEMENT SYSTEM (EMS)
 config.py  -  Central configuration
-------------------------------------------------------------
 All settings live here so you never have to hunt for them.
 Database details are read from ENVIRONMENT VARIABLES so that
 passwords are NOT hard-coded in the source code.

 PHASE 1: this file is created but not used yet.
 PHASE 3 / PHASE 4: it will be imported by app.py to connect
                    Flask to MySQL.
=============================================================
"""

import os


class Config:
    # --- Flask ---
    SECRET_KEY = os.getenv("EMS_SECRET_KEY", "ems-demo-secret-key-change-me")
    DEBUG = True

    # --- MySQL database ---
    DB_HOST = os.getenv("EMS_DB_HOST", "localhost")
    DB_PORT = int(os.getenv("EMS_DB_PORT", 3306))
    DB_USER = os.getenv("EMS_DB_USER", "root")
    DB_PASSWORD = os.getenv("EMS_DB_PASSWORD", "")          # set this in Phase 3
    DB_NAME = os.getenv("EMS_DB_NAME", "employee_management")

    # --- Uploads / folders ---
    UPLOAD_FOLDER = "uploads"          # Excel files uploaded by the user
    REPORT_FOLDER = "reports"          # generated Excel reports
    LOG_FOLDER = "logs"                # application log files
    ALLOWED_EXTENSIONS = {"xlsx", "xls"}
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024   # 5 MB max upload
