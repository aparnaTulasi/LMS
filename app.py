from flask import Flask
from flask_cors import CORS

from routes.courses import courses_bp
from routes.results import results_bp
from routes.profile import profile_bp
from routes.attendance import attendance_bp
from routes.payment import payments_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(courses_bp, url_prefix="/api")
app.register_blueprint(results_bp, url_prefix="/api")
app.register_blueprint(profile_bp, url_prefix="/api")
app.register_blueprint(attendance_bp, url_prefix="/api")
app.register_blueprint(payments_bp, url_prefix="/api")

@app.route("/")
def home():
    return {"status": "LMS Backend Running"}

if __name__ == "__main__":
    app.run(debug=True)
