# PracticalPath Frontend

A responsive multi-page frontend prototype for a free practical learning platform for college students.

## Included pages
- Home / landing page
- Register and login (browser-only demo)
- Student dashboard
- Explore technical fields
- Practical labs and activity detail pages
- Project library and project detail/submission pages
- Student community discussion board
- Mentor directory
- Student portfolio
- Profile settings

## Run locally
No build tools are required.

1. Extract the ZIP.
2. Open the `PracticalPath` folder in VS Code.
3. Open `index.html` in a browser, or use the VS Code Live Server extension.
4. Navigate using the top menu.

For best results, use Live Server so the project runs at a local web address.

## Demo behaviour
The frontend uses browser `localStorage` for demonstration:
- Register and log in with a demo account.
- Update a profile.
- Mark activities complete and save notes.
- Submit project links.
- Publish community discussions.

This is **not production authentication**. Demo passwords are stored in local browser storage and must never be used for real accounts. The Flask + PostgreSQL backend will replace this demo storage.

## Next backend integration
Suggested stack:
- Python Flask + Flask Blueprints
- PostgreSQL + SQLAlchemy
- Flask-Login + password hashing
- Flask-WTF CSRF protection
- Secure file storage
- Isolated code execution service (only if code execution is added)

See the architecture and database plan in the project specification developed in the conversation.

## Notes
- Mentor cards are illustrative sample profiles, not verified real mentors.
- External simulator links and real integrations can be added when their usage and availability are confirmed.
- The sample activities and project briefs are starter content and can be expanded by an administrator.
