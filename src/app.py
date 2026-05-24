"""
MIMO Podcast Host — Flask Web Application
"""

import os
import asyncio
import logging
from flask import Flask, request, jsonify, render_template
from src.core.engine import PodcastHostEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = PodcastHostEngine()


@app.route("/")
def index():
    return render_template("index.html", title="MIMO Podcast Host", tagline="AI Podcast Script Generator")


@app.route("/api/process", methods=["POST"])
def api_process():
    data = request.get_json()
    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400
    result = asyncio.run(engine.process(data))
    return jsonify(result)

    @app.route("/api/script", methods=["POST"])
    def api_script():
        """Generate podcast script"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/show-notes", methods=["POST"])
    def api_show-notes():
        """Generate show notes"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/templates", methods=["GET"])
    def api_templates():
        """Script templates"""
        return jsonify({"status": "ok", "history": engine.get_history()})


@app.route("/api/health")
def api_health():
    return jsonify({"status": "healthy", "model": "MiMo-V2.5", "name": "MIMO Podcast Host"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    logger.info(f"Starting MIMO Podcast Host on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
