import sqlite3
import os

DB_NAME = "kawach_sentinel.db"

def get_db_connection():
    """Generates a synchronous sqlite3 connection matrix"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_database_system():
    """Reads schema.sql to initialize tables and seed data on startup"""
    print("[*] Initializing Database System...")
    
    schema_path = "schema.sql"
    if not os.path.exists(schema_path):
        # Fallback query if file path nesting shifts during sandbox deployment
        schema_query = """
        CREATE TABLE IF NOT EXISTS watchlist (
            license_plate TEXT PRIMARY KEY, reason TEXT NOT NULL, risk_level TEXT DEFAULT 'CRITICAL'
        );
        CREATE TABLE IF NOT EXISTS intercepts_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT, camera_id TEXT NOT NULL, license_plate TEXT NOT NULL,
            state_name TEXT NOT NULL, city_name TEXT NOT NULL, junction_name TEXT NOT NULL, pts_clock REAL NOT NULL, timestamp TEXT NOT NULL
        );
        """
    else:
        with open(schema_path, "r") as f:
            schema_query = f.read()

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.executescript(schema_query)
        conn.commit()
        print("[+] KAWACH-SENTINEL Database Synchronized and Seeded Successfully.")
    except Exception as e:
        print(f"[-] Database Init Error: {e}")
    finally:
        conn.close()

def log_intercept_to_db(camera_id, license_plate, state, city, junction, pts_clock, timestamp):
    """Inserts verified real-time neural intercepts straight into the log block"""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO intercepts_log (camera_id, license_plate, state_name, city_name, junction_name, pts_clock, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (camera_id, license_plate, state, city, junction, pts_clock, timestamp))
        conn.commit()
    except Exception as e:
        print(f"[-] Failed to log intercept into SQLite: {e}")
    finally:
        conn.close()

def is_plate_blacklisted(license_plate):
    """Fast checker query to verify plates against the watchlist dictionary"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM watchlist WHERE license_plate = ?", (license_plate,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

if __name__ == "__main__":
    init_database_system()
