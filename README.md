# Voice-Controlled Assistant — Web Edition

A responsive web version of the Voice-Controlled Assistant for Android, tablet and laptop browsers.

## Features
- Browser microphone voice recognition
- Browser text-to-speech
- Google, YouTube, LinkedIn and GitHub
- Web search
- Time and date
- Weather
- Calculator
- Responsive mobile/tablet/desktop UI
- Flask backend
- Render-ready deployment files

## Local Run
```bash
python -m pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Deployment
Create a Render Web Service from this project/repository.
Build command:
`pip install -r requirements.txt`
Start command:
`gunicorn app:app`

After deployment, Render provides a public HTTPS URL that can be shared on WhatsApp and opened on Android, tablet or laptop.
