import os

from .app import app


def main() -> None:
    app.run(
        host="0.0.0",
        port=5000,
        debug=os.environ.get("DEBUG", "False").lower() == "true",
    )
