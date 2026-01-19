from app import create_app, db
import os

app = create_app()

if __name__ == "__main__":
    # Ensure instance folder exists
    instance_path = os.path.join(os.path.dirname(__file__), "instance")
    if not os.path.exists(instance_path):
        os.makedirs(instance_path)

    # Create DB
    with app.app_context():
        db.create_all()

    app.run(debug=True, port=5000)
