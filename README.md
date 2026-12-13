# Munavvara’s portfolio

A four-page Flask site with a light and dark theme.

## Run locally on Windows

Open the folder containing app.py in PowerShell.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app app run --debug
```

Visit http://127.0.0.1:5000/ and stop the local server with Ctrl+C.

## How it works

Each route in app.py renders a template. All four pages extend layout.html.
The Projects page loops over the projects list in app.py. Copy a dictionary
and change its values to add a project. The image and alt fields can be
omitted together for a text-only entry. The theme button toggles the dark
class on the body and saves the choice in localStorage.

## Design references

- [Derek Sivers](https://sive.rs/) inspired the short home introduction.
- [Brittany Chiang](https://brittanychiang.com/) inspired the tools listed beside each project.

