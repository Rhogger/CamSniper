#!/usr/bin/env python3
"""Servidor local: HTML, imagens e JSON em templates/."""

import argparse
from pathlib import Path

from flask import Flask, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
IMG_DIR = TEMPLATES_DIR / "img"
INDEX_FILE = "jatai_motors.html"

app = Flask(__name__)


@app.route("/")
def index():
    return send_from_directory(TEMPLATES_DIR, INDEX_FILE)


@app.route("/vehicles.json")
def vehicles():
    return send_from_directory(TEMPLATES_DIR, "vehicles.json")


@app.route("/img/<path:filename>")
def images(filename: str):
    return send_from_directory(IMG_DIR, filename)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Servidor local Jataí Motors")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    print(f"Servidor em http://{args.host}:{args.port}")
    app.run(host=args.host, port=args.port, debug=args.debug)
