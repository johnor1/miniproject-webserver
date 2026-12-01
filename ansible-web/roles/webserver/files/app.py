from flask import Flask
import psycopg2
from contextlib import closing

app = Flask(__name__)

@app.route("/")
def home():
    with closing(psycopg2.connect(
        host="localhost",
        database="web_db",
        user="webuser",
        password="test"
    )) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.execute("""
                    UPDATE visitor_counter
                    SET count = count + 1
                    WHERE id = 1
                    RETURNING count;
                """)

                visits = cur.fetchone()[0]

    return f"<html><h1>Miniprojekti</h1><p>Kävijöitä sivulla: {visits}</p></html>\n"
