# Design

## Flow

1. The browser sends the question to our Flask server.
2. The server checks that the question is not empty and not too long.
3. The server finds the best FAQ section by matching words.
4. If no section is found, reply:
   "I do not know. Please contact the office."
5. If a section is found, ask the AI to answer using only that section.
6. If the AI is unavailable, show the FAQ section text instead.

---

## Files

| File | One job |
|------|---------|
| app.py | Web routes: page, API, health |
| service.py | Decides what to reply |
| faq.py | Reads the FAQ and finds a section |
| ai.py | Calls the AI model |
| limiter.py | Limits AI calls per minute |
| data/faq.md | The approved FAQ text |
| templates/index.html | The web page |
| static/style.css | Colours and layout |
| tests/ | Automatic tests |

---

## Routes

| Route | Method | Gives |
|-------|--------|-------|
| / | GET, POST | The web page |
| /api/ask | POST | JSON: ok, answer, source, mode |
| /health | GET | JSON: status |

---

## Decisions

- Flask is small and easy to explain.
- Word matching is enough for a small FAQ.
- The AI key is stored in an environment variable.
- No database because the app stores no student data.

---

## Build Route

Python + Flask
No database
Word matching search
Google Gemini API

Approved by: ____________________

Date: ____________________