from flask import Flask, Response
import sqlite3
import json

app = Flask(__name__)

DB_NAME = "StudentDatabase.db"
TABLE_NAME = "student_results"

@app.route("/students", methods=["GET"])
def get_students():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Only 20 rows and no OrderedDict overhead
    query = f"""
    SELECT Student_ID, Student_Name, Hindi, English, Science, Maths,
           History, Geograpgy, Total, Results
    FROM {TABLE_NAME}
    LIMIT 20
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    columns = [c[0] for c in cursor.description]
    conn.close()

    data = [dict(zip(columns, row)) for row in rows]
    return Response(json.dumps(data), mimetype="application/json")

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)