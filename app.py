from flask import Flask
import psycopg2, os

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host=os.environ["DATABASE_HOST"],
        dbname=os.environ["DATABASE_NAME"],
        user=os.environ["DATABASE_USER"],
        password=os.environ["DATABASE_PASSWORD"]
    )
    return conn

@app.route("/")
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT NOW();")
    time = cur.fetchone()[0]
    cur.execute("SELECT * FROM users);")
    users = cur.fetchone()[0]

    cur.close()
    conn.close()
    return f"Hello from Flask! Current DB time: {time}"
    return f"\n Here are the list of users : {users}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

