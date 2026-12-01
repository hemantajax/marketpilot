# Local development

Install Node.js 22.22.3 or newer within the 22.x line, or Node.js 26 and Python 3.12. The initial scaffold uses fixed sample quotes and runs without MongoDB or broker credentials.

## Start the API

From the repository root, run the following commands in one terminal.

```sh
cd backend/api
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[test]'
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Start the dashboard

From the repository root, run the following commands in another terminal.

```sh
cd frontend/dashboard
npm ci
npm start
```

Open <http://127.0.0.1:4200>. The dev server proxies `/api` to FastAPI on port 8000.

## Validate changes

- From `backend/api` with the virtual environment active, run `python -m pytest`.
- From `frontend/dashboard`, run `npm run build`.
- With both servers running, check `curl -fsS http://127.0.0.1:4200/api/health` for `{"status":"ok"}`. Open the dashboard and check for the Sample data label and USD and INR quotes.
- Stop FastAPI and reload the dashboard. Check that the error and Retry button appear. Restart FastAPI and select Retry to reload the watchlist.

## Local credentials

For future integrations, copy `.env.example` to `.env` at the repository root and set the required values there. FastAPI reads this file server-side. Keep broker exports in the ignored `.local/` directory.
