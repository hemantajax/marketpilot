# Local development

Install Node.js 22.22.3 or newer within the 22.x line, or Node.js 26. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) for the backend. uv can install the Python 3.12 version selected in `backend/api/.python-version`. The watchlist requires local MongoDB and uses sample quotes without broker credentials.

## Start the API

From the repository root, run the following commands in one terminal.

```sh
cd backend/api
uv run --locked uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Open <http://127.0.0.1:8000/docs> to try the API.

`uv run --locked` checks `uv.lock`, prepares the local `.venv`, and runs the command inside it. Run `uv sync --locked` if you want to prepare the environment separately, for example before selecting `backend/api/.venv/bin/python` in VS Code.

## Start the dashboard

From the repository root, run the following commands in another terminal.

```sh
cd frontend/dashboard
npm ci
npm start
```

Open <http://127.0.0.1:4200>. The dev server proxies `/api` to FastAPI on port 8000.

## Validate changes

- With MongoDB running, run `uv run --locked pytest` in `backend/api`. The watchlist tests create and clean up isolated databases.
- From `frontend/dashboard`, run `npm run build`.
- With both servers running, check `curl -fsS http://127.0.0.1:4200/api/health` for `{"status":"ok"}`. Open the landing page, select **Open watchlist**, and check for the Sample data label and USD and INR quotes. Refresh `/watchlist` to verify that it also works as a direct link.
- Add a symbol, reload the page, remove the symbol, and reload again to verify persistence. Symbols without a sample quote show the exchange currency and an unavailable price.
- Select **AAPL** or **INFY** in the watchlist to view indicators calculated from synthetic daily candles. Symbols without sample history show an empty state.
- Open **Scanner** and filter the sample signals from the saved watchlist. On **Paper trading**, review and approve or reject a demo order. On **Research**, select a symbol and download its Markdown packet.
- Stop FastAPI and reload the dashboard. Check that the error and Retry button appear. Restart FastAPI and select Retry to reload the watchlist.

## Local credentials

For future integrations, copy `.env.example` to `.env` at the repository root and set the required values there. FastAPI reads this file server-side. Keep broker exports in the ignored `.local/` directory.

## MongoDB for persistent watchlist development

On macOS with Homebrew, install and start MongoDB Community 8.0 as a user service.

```sh
brew update
brew tap mongodb/brew
brew trust mongodb/brew
brew install mongodb-community@8.0
brew services start mongodb-community@8.0
mongosh 'mongodb://127.0.0.1:27017' --quiet --eval 'db.adminCommand({ ping: 1 })'
```

Expect `{ ok: 1 }`. Keep MongoDB bound to loopback for local development. FastAPI defaults to `mongodb://127.0.0.1:27017` and the `marketpilot` database. Set `MONGODB_URI` or `MONGODB_DATABASE` in the root `.env` to override those defaults.

On Apple Silicon, if your terminal cannot find `brew` or `mongosh`, run `eval "$(/opt/homebrew/bin/brew shellenv)"` first.
