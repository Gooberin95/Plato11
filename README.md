# Cedarwharf Construction

One-page Reflex demo for a Seattle general contractor. The business name, phone, email, projects, and reviews are placeholders. The quote form stays on the page: submitting it shows a confirmation and does not email or store anything.

## Local setup

Python 3.14.

```bash
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
reflex run
```

Open http://localhost:3000.

## Edit the words

Name, phone, email, services, projects, and reviews live in `cedarwharf/copy.py`.

The job-site photo is `assets/background.webp`. It sits on a `position: fixed` layer (not `background-attachment: fixed`) so it stays still while the page scrolls, including on iOS Safari.
