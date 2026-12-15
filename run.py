from app import create_app
from app.extensions import db
from app.models.application import Application

app = create_app()

with app.app_context():
    db.create_all()
    # with app.app_context():
    #     application = Application(
    #     company="IBM",
    #     role="Java Developer",
    #     status="Applied"
    # )

    # db.session.add(application)
    # db.session.commit()
    

if __name__ == "__main__":
    app.run(debug=True)