from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/clients")
def clients():
    try:
        conn = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "clienthub-db"),
            user=os.getenv("MYSQL_USER", "clienthub_user"),
            password=os.getenv("MYSQL_PASSWORD", "root"),
            database=os.getenv("MYSQL_DATABASE", "clienthub")
        )
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(50) NOT NULL
            )
        """)

        cursor.execute("SELECT COUNT(*) FROM clients")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO clients (name) VALUES ('Romain')")
            conn.commit()

        cursor.execute("SELECT * FROM clients")
        rows = cursor.fetchall()
        conn.close()

        return {"clients": [{"id": r[0], "name": r[1]} for r in rows]}

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
