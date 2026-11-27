import os
import platform
import socket

from flask import Flask, jsonify, render_template

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.get("/")
def home():
    return render_template("index.html", version=VERSION)


@app.get("/system")
def system():
    return render_template(
        "system.html",
        hostname=socket.gethostname(),
        python_version=platform.python_version(),
        version=VERSION,
    )


@app.get("/health")
def health():
    return jsonify(status="UP", version=VERSION, hostname=socket.gethostname())
