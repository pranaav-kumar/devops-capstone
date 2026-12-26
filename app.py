import os
from flask import Flask

# Create the web application
app = Flask(__name__)

# The visit count is saved in <DATA_DIR>/visits.txt
# Default directory is /data
DATA_FILE = os.path.join(
    os.getenv("DATA_DIR", "/data"),
    "visits.txt"
)

# This function runs every time someone opens the home page "/"
@app.route("/")
def hello():

    # Create the data folder if it does not exist
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    # Read the old count; start at 0 on the first visit
    count = 0

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            count = int(f.read() or 0)

    # Add this visit and save the new count
    count += 1

    with open(DATA_FILE, "w") as f:
        f.write(str(count))

    # The greeting can be changed with the GREETING environment variable
    greeting = os.getenv("GREETING", "Hello from Python v3")

    # Send the text back to the browser or curl
    return f"{greeting}! Visits: {count}\n"

# Start the server when the file is run
# 0.0.0.0 accepts connections from outside the container
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
