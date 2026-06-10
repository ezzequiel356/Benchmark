import os
from datetime import datetime
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)
INSTANCE_NAME = os.environ.get("INSTANCE_NAME", "api-1")

def get_db():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", "root"),
        database=os.environ.get("DB_NAME", "benchmark")
    )

def parse_sent_at(sent_at_str):
    sent_at_str = sent_at_str.replace("Z", "+00:00")
    dt = datetime.fromisoformat(sent_at_str)
    return dt.strftime("%Y-%m-%d %H:%M:%S.%f")

@app.route("/api/benchmark", methods=["POST"])
def benchmark():
    data = request.get_json()
    test_id = data["test_id"]
    request_id = data["request_id"]
    value = data["value"]
    description = data.get("description", "")
    sent_at = data["sent_at"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.callproc("insert_benchmark_record", [
        test_id, request_id, value, description, parse_sent_at(sent_at), INSTANCE_NAME
    ])
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "status": "ok",
        "test_id": test_id,
        "request_id": request_id,
        "value": value,
        "description": description,
        "sent_at": sent_at,
        "service_instance": INSTANCE_NAME
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
