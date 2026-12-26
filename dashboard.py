import csv
import os
from flask import Flask, render_template_string

app = Flask(__name__)
LOG_FILE = "incidents.csv"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>BadUSB Guard Dashboard</title>
    <meta http-equiv="refresh" content="3">
    <style>
        body { font-family: Arial, sans-serif; background: #111827; color: #f3f4f6; padding: 30px; }
        h1 { color: #38bdf8; }
        .card { background: #1f2937; padding: 15px 20px; border-radius: 8px; display: inline-block; margin-bottom: 20px; }
        table { width: 100%; border-collapse: collapse; background: #1f2937; border-radius: 8px; overflow: hidden; }
        th, td { padding: 12px 15px; text-align: left; border-bottom: 1px solid #374151; }
        th { background: #374151; color: #38bdf8; }
        tr:hover { background: #2d3748; }
        .badge { background: #ef4444; color: white; padding: 4px 8px; border-radius: 4px; font-size: 12px; }
    </style>
</head>
<body>
    <h1>BadUSB Guard — Live Incident Dashboard</h1>
    <div class="card">
        <strong>Total Alerts Detected:</strong> {{ incidents|length }} &nbsp;|&nbsp;
        <em>Auto-refreshes every 3 seconds</em>
    </div>

    <table>
        <tr>
            <th>Timestamp</th>
            <th>Event</th>
            <th>Avg Delay (ms)</th>
            <th>Variation (ms)</th>
            <th>Action</th>
        </tr>
        {% for row in incidents %}
        <tr>
            <td>{{ row[0] }}</td>
            <td><span class="badge">{{ row[1] }}</span></td>
            <td>{{ row[2] }}</td>
            <td>{{ row[3] }}</td>
            <td>{{ row[4] }}</td>
        </tr>
        {% else %}
        <tr>
            <td colspan="5">No incidents logged yet. System is monitoring...</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route("/")
def home():
    incidents = []
    if os.path.isfile(LOG_FILE):
        with open(LOG_FILE, mode="r") as f:
            reader = list(csv.reader(f))
            if len(reader) > 1:
                incidents = list(reversed(reader[1:]))  # Newest first
    return render_template_string(HTML_TEMPLATE, incidents=incidents)

if __name__ == "__main__":
    app.run(debug=True, port=5000)