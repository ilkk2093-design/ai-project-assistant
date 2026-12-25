# AI Project Assistant

A lightweight project and task manager built with **Python, Flask, and SQLite**. Organize projects, add tasks, track completion, and monitor progress from a clean dashboard.

> **Project scope:** This is a practical starter application for project organization. It does not call an AI model or generate AI content yet; the name describes its intended direction and can be extended with an AI integration later.

## Features

- Dashboard with project, task, and completed-task totals.
- Create, edit, view, and delete projects.
- Set project status: Planning, In progress, or Completed.
- Add tasks, mark them complete/incomplete, and delete them.
- Automatic project progress calculation.
- SQLite database created automatically on first run.
- Responsive interface for desktop and mobile.
- No external database or paid API required.

## Preview

The dashboard provides a quick overview of all projects, task counts, and progress bars. Each project has a detail page for managing its tasks.

## Tech stack

- **Backend:** Python 3.9+ and Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, Jinja templates

## Project structure

```text
ai-project-assistant/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── instance/              # Created automatically; local database lives here
├── static/
│   └── style.css
└── templates/
    ├── base.html
    ├── index.html
    ├── project_form.html
    ├── project_detail.html
    └── 404.html
```

## Getting started

### 1. Requirements

- Python 3.9 or newer
- pip

### 2. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-project-assistant.git
cd ai-project-assistant
```

Replace `YOUR-USERNAME` with your GitHub username.

### 3. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

**Windows:**

```powershell
$env:FLASK_APP = "app.py"
python app.py
```

**macOS / Linux:**

```bash
export FLASK_APP=app.py
python app.py
```

Open **http://127.0.0.1:5000** in your browser. The SQLite database and tables are initialized automatically when the application starts.

For local development with Flask's debug reloader:

```bash
flask --app app run --debug
```

Do not enable debug mode on a public production server.

## How to use it

1. Select **Create a project** on the dashboard.
2. Enter a project name, description, and status.
3. Open the project to add tasks.
4. Use the checkbox beside a task to mark it complete or incomplete.
5. Edit or delete the project using the controls on its detail page.
6. Watch the progress percentage update as tasks are completed.

## Configuration

The app supports these environment variables:

| Variable | Purpose | Default |
|---|---|---|
| `SECRET_KEY` | Flask session signing key | Development fallback in `app.py` |
| `DATABASE_PATH` | Optional custom SQLite file path | `instance/projects.db` |
| `FLASK_DEBUG` | Enables Flask debug mode when set to `1` | Disabled |

For a deployment, set a strong, unique `SECRET_KEY` in the environment and use a production WSGI server such as Gunicorn. Do not commit real secrets or your local database to Git.

## Data and privacy

Project and task records are stored in a local SQLite database. The application does not send project data to a third-party service. Back up the database file if you need to preserve your data.

## Current limitations

- No user accounts or multi-user permissions.
- No cloud synchronization.
- No AI model integration in this starter version.
- No automated tests included yet.

This version is intended for local use and as a foundation for future development. Before exposing it to the public internet, add authentication, CSRF protection, production configuration, and appropriate deployment hardening.

## Roadmap

- [ ] User accounts and secure authentication
- [ ] AI-assisted task breakdown and project summaries
- [ ] Due dates, priorities, and reminders
- [ ] Search and filtering
- [ ] Automated tests and CI workflow
- [ ] Export and import project data

## Contributing

Contributions, bug reports, and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature`.
3. Commit your changes: `git commit -m "Add your feature"`.
4. Push the branch: `git push origin feature/your-feature`.
5. Open a Pull Request describing the change.

Please keep changes focused and include steps to reproduce any reported bug.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).

---

Made with Python and Flask.
