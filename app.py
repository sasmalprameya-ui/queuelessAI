from flask import Flask, render_template
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


@app.route("/")
def splash():
    return render_template("splash.html")

@app.route("/login")
def login():
    return render_template("login.html")

#@app.route("/dashboard")
#def dashboard():
   # return render_template("dashboard.html")

from routes.queue_routes import queue_bp

app.register_blueprint(queue_bp)  

from routes.auth import auth_bp

app.register_blueprint(auth_bp)

from routes.dashboard import dashboard_bp
app.register_blueprint(dashboard_bp)


if __name__ == "__main__":
    app.run(debug=True)