from flask import Flask, request
import subprocess
import json
import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return "Webhook server is ready to receive POST requests.", 200

    print("\n===================================")
    print("Alert received!")
    print(datetime.datetime.now())
    print("===================================\n")

    # Print Alertmanager payload
    try:
        data = request.get_json()
        print(json.dumps(data, indent=4))
    except Exception:
        print("No JSON payload received.")

    print("\nExecuting Ansible Playbook...\n")

    result = subprocess.run(
        [
            "ansible-playbook",
            "-i",
            "hosts",
            "restart_nginx.yml"
        ],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.stderr:
        print(result.stderr)

    return "Webhook executed successfully", 200


@app.route("/health", methods=["GET"])
def health():
    return "Webhook server is running", 200


if __name__ == "__main__":
    print("Webhook Server Started on Port 5001")
    app.run(host="0.0.0.0", port=5001)