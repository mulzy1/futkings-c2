from flask import Flask, request, jsonify
import os
import json
import time

app = Flask(__name__)

# In-memory storage (for free tier — no DB needed)
agents = {}
last_command = {}

@app.route('/command', methods=['POST'])
def command():
    data = request.json
    agent_id = data.get('agent_id')
    if not agent_id:
        return jsonify({}), 400

    # Store agent status
    agents[agent_id] = {
        "machine": data.get('machine', 'unknown'),
        "status": data.get('status', {}),
        "last_seen": time.time()
    }

    # Return pending command
    cmd = last_command.pop(agent_id, None)
    if cmd:
        return jsonify(cmd)
    return jsonify({})

@app.route('/send_command/<agent_id>', methods=['POST'])
def send_command(agent_id):
    cmd_data = request.json
    if not cmd_data:
        return jsonify({"error": "No command"}), 400
    last_command[agent_id] = cmd_data
    return jsonify({"status": "command sent"})

@app.route('/list_agents', methods=['GET'])
def list_agents():
    # Remove stale agents (older than 5 min)
    cutoff = time.time() - 300
    for aid in list(agents.keys()):
        if agents[aid]['last_seen'] < cutoff:
            del agents[aid]
    return jsonify(agents)

@app.route('/download/<path:filename>', methods=['GET'])
def download_file(filename):
    try:
        # Serve from /static
        with open(f"static/{filename}", "r", encoding="utf-8") as f:
            content = f.read()
        return content, 200, {'Content-Type': 'text/plain'}
    except:
        return "File not found", 404

@app.route('/health', methods=['GET'])
def health():
    return "OK", 200

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8000))
    app.run(host='0.0.0.0', port=port)