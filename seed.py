from app import create_app
from app.extensions import db
from app.models import Field, Activity, Project

app = create_app()
FIELDS = ["Computer Science", "Electronics", "Electrical", "Mechanical",
          "Civil", "Data Science", "Cybersecurity", "Artificial Intelligence"]
with app.app_context():
    db.create_all()
    if Field.query.count() == 0:
        by_name = {}
        for name in FIELDS:
            obj = Field(name=name)
            db.session.add(obj)
            by_name[name] = obj
        db.session.flush()
        activities = [
            ("Build a personal portfolio", "Create a responsive portfolio using HTML and CSS.", "Beginner", "Computer Science"),
            ("Explore a digital logic simulator", "Implement and test basic logic gates.", "Beginner", "Electronics"),
            ("Analyse a public dataset", "Clean a dataset and communicate three insights.", "Intermediate", "Data Science"),
            ("Inspect a sample network", "Draw a small network and document its addressing plan.", "Intermediate", "Cybersecurity"),
            ("Model a simple mechanism", "Create a basic mechanical design and explain its motion.", "Beginner", "Mechanical"),
            ("Prototype a smart system", "Describe an AI-enabled solution to a practical problem.", "Intermediate", "Artificial Intelligence"),
        ]
        for title, desc, level, field in activities:
            db.session.add(Activity(title=title, description=desc, difficulty=level, field=by_name[field]))
        projects = [
            ("Student portfolio website", "Build a responsive portfolio with projects and contact details.", "Computer Science"),
            ("Data analysis report", "Analyse a real dataset and present findings with charts.", "Data Science"),
            ("IoT environment monitor", "Design a sensor-based monitoring prototype.", "Electronics"),
            ("Network security checklist", "Prepare a practical security checklist for a small network.", "Cybersecurity"),
            ("AI study assistant concept", "Prototype a study assistant and document its limitations.", "Artificial Intelligence"),
            ("Sustainable building model", "Propose a model that improves energy efficiency.", "Civil"),
        ]
        for title, desc, field in projects:
            db.session.add(Project(title=title, description=desc, field=by_name[field]))
        db.session.commit()
        print("PracticalPath starter data inserted.")
    else:
        print("Database already has fields; seed skipped.")
