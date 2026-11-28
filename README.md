# MoneyPilot AI — Version 1

A local Streamlit prototype for discovering illustrative side-business ideas, drafting a starter business plan, preparing marketing copy, and tracking income/expenses.

## Run on Windows

1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. Extract this ZIP.
3. Open Command Prompt in the extracted `moneypilot_ai_v1` folder.
4. Run:

```bash
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

5. Your browser should open the app. If not, visit http://localhost:8501

## What works in v1

- Income idea finder with a starting-budget filter
- Template-based business plan generator with Markdown download
- Marketing draft generator
- Local SQLite income/expense tracker with CSV export
- Launch and basic UK compliance checklist

## Current limitations

This is a prototype, not a finished commercial product. The writing and planning tools are template-based and do not call a live AI model. Data is stored locally in `moneypilot.db` on the computer running the app. There is no login, cloud database, subscription billing, mobile app, or verified opportunity feed.

## Suggested next development steps

1. Test the prototype with real target users.
2. Pick one customer segment and one paid problem to solve.
3. Add a secure server-side AI integration (never put an API key in browser code).
4. Add authentication and cloud storage.
5. Add subscription billing only after validating demand.
6. Add privacy, terms, refund/cancellation, security and support processes before public launch.

Do not describe illustrative business ideas as vetted opportunities or promise users earnings. Obtain appropriate professional advice for tax, privacy and regulated activities.
