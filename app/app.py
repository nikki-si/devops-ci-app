"""HTTP service used to verify builds and deployments."""

from flask import Flask, jsonify


def create_app():
    """Create the service and register its routes."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Report that the service is ready."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Report the deployed service version."""
        return jsonify(service="devops-ci-app", version="1.1.0-vasilevskaya", status="running")

    return application


app = create_app()
