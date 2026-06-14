from flask import Flask
from routes.travel_routes import travel_bp

app = Flask(__name__)

app.register_blueprint(travel_bp)

if __name__ == "__main__":
    app.run(debug=True)