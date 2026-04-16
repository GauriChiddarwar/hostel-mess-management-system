from flask import Flask, render_template
from config import Config

# Import Blueprints
from modules.auth.routes import auth_bp
from modules.menu.routes import menu_bp
from modules.food_waste.routes import food_waste_bp
from modules.rush_monitor.routes import rush_bp
from modules.feedback.routes import feedback_bp
from modules.auth.routes import student_bp  


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(menu_bp)
    app.register_blueprint(food_waste_bp)
    app.register_blueprint(rush_bp)
    app.register_blueprint(feedback_bp)
    app.register_blueprint(student_bp)
    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/about")
    def about():
        return render_template("about.html")

    @app.route("/features")
    def features():
        return render_template("features.html")

    @app.route("/contact")
    def contact():
        return render_template("contact.html")
    
    @app.route("/staff/dashboard")
    def staff_dashboard():
        return render_template("staff/dashboard.html")
    

    @app.route("/student/dashboard")
    def student_dashboard():
         return render_template("student/dashboard.html")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)