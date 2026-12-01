# MarketPilot AI
## Architecture, Technical Design & Development Roadmap

**Repository:** `https://github.com/hemantajax/marketpilot`
**Project:** MarketPilot AI
**Status:** Initial development
**Architecture:** Monorepo
**Primary goal:** AI-assisted stock research, buy/sell opportunity detection, portfolio monitoring and approval-based trading.

---

# 1. Project Vision

Build a personal AI-assisted trading platform that helps identify potential stock opportunities, monitor existing investments, analyze market conditions and manage exits.

The application should support:

1. Discovering potential buy opportunities.
2. Monitoring existing holdings for sell, reduce or hold decisions.
3. Technical analysis using indicators and price action.
4. AI-assisted fundamental, technical and market research.
5. Dynamic trailing-stop monitoring.
6. Portfolio and risk management.
7. Backtesting and paper trading.
8. Approval-based live trading through supported broker integrations.

**Important principle:** AI provides research and recommendations. Deterministic strategy and risk engines control trading eligibility. Live orders always require explicit user approval.

The system must not promise profits or assume that an AI-generated recommendation is correct.

# 2. Technology Stack

## 2.1 Frontend

| Technology | Purpose |
|---|---|
| Angular 22 | Main dashboard |
| TypeScript | Application development |
| Bootstrap 5 | Responsive UI |
| Angular Signals | UI state management |
| RxJS | Asynchronous data streams |
| Angular Router | Lazy-loaded application modules |
| Charts | Stock charts and portfolio visualizations |
| WebSocket | Live updates and notifications |

Frontend principles:

- Standalone Angular components.
- Lazy-loaded feature routes.
- Signals for local state.
- RxJS for asynchronous workflows.
- Reusable components and services.
- Responsive desktop-first dashboard.
- Bootstrap 5 rather than Tailwind.
- Strict TypeScript and reusable interfaces.

## 2.2 Backend

| Technology | Purpose |
|---|---|
| Python | Main backend language |
| FastAPI | REST API framework |
| Pydantic | Validation and data contracts |
| pandas | Market data processing |
| NumPy | Numerical analysis |
| pytest | Automated testing |
| APScheduler | Initial scheduled jobs |

Python is the primary backend language because of its strong ecosystem in AI, quantitative finance, data processing and machine learning.

We will start with a modular monolith rather than microservices.

## 2.3 Database

**MongoDB Community Edition — local first, starting in Phase 1**

Use MongoDB for:

- User settings.
- Watchlists.
- Instruments.
- Market snapshots.
- Portfolio holdings.
- Trading signals.
- AI research results.
- Paper orders.
- Live order records.
- Strategy configurations.
- Trade history.
- Audit logs.

Keep MongoDB data outside the Git repository.

## 2.4 Background Processing

Initially:

- APScheduler for periodic scans.
- Python background tasks for lightweight jobs.
- A single active scheduler instance.

Later, if workload justifies it:

- Redis for queueing and coordination.
- Celery for distributed background workers.

Avoid adding infrastructure before it is needed.

## 2.5 AI Providers

Initial provider:

- Browser-assisted ChatGPT research workflow.

Future provider:

- OpenAI API.

Both will implement a common AI provider interface.

The application will not treat the ChatGPT website as an unofficial API. Browser-assisted mode will use a human handoff: generate a research packet, submit it to ChatGPT, and import its structured response.

No paid AI API is required for the first milestone.

# 3. High-Level Architecture

```text
                 ANGULAR 22 DASHBOARD
                 Bootstrap 5 / TypeScript
                          |
                          |
                    REST / WebSocket
                          |
                          v
                   FASTAPI BACKEND
                          |
        +-----------------+------------------+
        |                 |                  |
        v                 v                  v
   MARKET DATA       STRATEGY ENGINE     AI PROVIDERS
        |                 |                  |
        |                 |          +-------+-------+
        |                 |          |               |
        |                 |       Browser          OpenAI
        |                 |       Assisted         API (future)
        |                 |
        |          +------+------+
        |          |             |
        |          v             v
        |       BUY ENGINE    SELL ENGINE
        |          |             |
        |          +------+------+
        |                 |
        |                 v
        |           RISK ENGINE
        |                 |
        |                 v
        |          PAPER TRADING
        |                 |
        |                 v
        |          USER APPROVAL
        |                 |
        |                 v
        |          BROKER ADAPTER
        |                 |
        +-----------------+
                          |
                          v
                       MONGODB
```

# 4. GitHub Repository Structure

Keep frontend and backend in the same repository. Keep ongoing project documentation in `docs/` and repository instructions in root `AGENTS.md`. This tree describes the target layout as features are added.

```text
marketpilot/
│
├── README.md
├── AGENTS.md
├── .gitignore
├── .env.example
├── docker-compose.yml
│
├── frontend/
│   └── dashboard/
│       ├── src/
│       │   ├── app/
│       │   │   ├── core/
│       │   │   ├── shared/
│       │   │   └── features/
│       │   │       ├── dashboard/
│       │   │       ├── watchlist/
│       │   │       ├── scanner/
│       │   │       ├── portfolio/
│       │   │       ├── positions/
│       │   │       ├── trading-signals/
│       │   │       ├── ai-analysis/
│       │   │       ├── paper-trading/
│       │   │       ├── orders/
│       │   │       ├── risk-management/
│       │   │       └── settings/
│       │   └── environments/
│       └── angular.json
│
├── backend/
│   └── api/
│       ├── pyproject.toml
│       ├── requirements/
│       ├── app/
│       │   ├── main.py
│       │   ├── core/
│       │   ├── database/
│       │   ├── api/
│       │   ├── models/
│       │   ├── schemas/
│       │   ├── modules/
│       │   │   ├── market_data/
│       │   │   ├── instruments/
│       │   │   ├── watchlists/
│       │   │   ├── portfolio/
│       │   │   ├── indicators/
│       │   │   ├── scanner/
│       │   │   ├── strategies/
│       │   │   ├── buy_engine/
│       │   │   ├── sell_engine/
│       │   │   ├── trailing_stops/
│       │   │   ├── risk/
│       │   │   ├── ai/
│       │   │   ├── paper_trading/
│       │   │   ├── approvals/
│       │   │   ├── orders/
│       │   │   └── brokers/
│       │   └── jobs/
│       └── tests/
│
├── contracts/
│   ├── trade-signal.schema.json
│   ├── ai-analysis.schema.json
│   └── order.schema.json
│
├── docs/
│   ├── plan.md
│   ├── local-development.md
│   ├── architecture.md
│   ├── trading-strategy.md
│   ├── risk-management.md
│   ├── ai-providers.md
│   ├── broker-integration.md
│   └── development-roadmap.md
│
├── scripts/
│   ├── start-macbook.sh
│   └── start-imac.sh
│
└── .local/
```

`.local/` is for local-only files and must be excluded from Git.

MongoDB's actual database files should use its configured data directory, not a folder inside this repository.

# 5. Application Features

## 5.1 Dashboard

MarketPilot is a companion to INDmoney. Keep the dashboard focused on the watchlist, buy candidates, and held stocks that need review. Show the sample watchlist first and add candidates and alerts as the corresponding engines become available.

Use INDmoney for transaction history, portfolio accounting, and routine P&L. Import only the holdings or trade details needed for monitoring and research. Keep US and Indian instruments identifiable by exchange and currency.

## 5.2 Watchlist Management

Features:

- Add/remove symbols.
- Organize symbols into groups.
- Track current price.
- Track daily percentage change.
- Track volume.
- Show technical indicators.
- Show latest signals.
- Mark symbols as owned or watch-only.

Initial scope should focus on a manageable list of liquid instruments rather than scanning every listed stock.

## 5.3 Market Data Provider

Create a provider abstraction.

Responsibilities:

- Fetch quotes.
- Fetch historical candles.
- Fetch intraday candles.
- Fetch volume.
- Track timestamps.
- Track exchange and currency.
- Identify delayed or stale data.

Start with mock data and a supported free data source where its terms permit use.

Never assume that all market data is real-time or suitable for execution.

## 5.4 Technical Indicators

Initial indicators:

| Indicator | Purpose |
|---|---|
| EMA 20 | Short-term trend |
| EMA 50 | Medium-term trend |
| EMA 200 | Long-term trend |
| RSI | Momentum |
| MACD | Trend/momentum confirmation |
| VWAP | Intraday reference |
| ATR | Volatility and stop calculations |
| Relative Volume | Volume confirmation |
| Support/Resistance | Potential price levels |

Do not generate buy signals from RSI alone.

Combine price structure, trend, momentum, volume and risk/reward.

## 5.5 Buy Opportunity Engine

Identify possible new entries.

Evaluate:

- Trend direction.
- Price relative to EMA levels.
- RSI behavior.
- MACD confirmation.
- Volume expansion.
- Support and resistance.
- ATR and volatility.
- Market condition.
- Liquidity.
- Risk/reward.

Each candidate should include:

- Symbol.
- Market.
- Current price and timestamp.
- Proposed entry zone.
- Invalidation level.
- Stop-loss reference.
- Target scenarios.
- Position-size suggestion.
- Technical reasons.
- Fundamental/news risks.
- Signal confidence and uncertainty.

Possible signal states:

- BUY_CANDIDATE
- WATCH
- NO_TRADE

A candidate is not an instruction to place an order.

## 5.6 Sell and Existing Position Monitor

The sell engine must be independent of the buy scanner.

A stock may be unsuitable for a new purchase but still be worth holding for someone who already owns it.

Monitor:

- Entry price.
- Current price.
- Highest price since entry.
- Unrealized profit/loss.
- Trend deterioration.
- Support breaks.
- ATR-based trailing stop.
- Risk limits.
- Upcoming company or market events where data is available.

Possible decisions:

- HOLD
- WATCH
- PARTIAL_SELL
- EXIT

### Dynamic trailing stop

Use a configurable trailing-stop method.

Example Chandelier-style concept:

```text
Trailing Stop =
Highest High Since Entry - (ATR × Multiplier)
```

The stop should ratchet upward as the position makes new highs and should not move downward.

The ATR multiplier must be configurable and validated through historical testing. It is not a universal fixed value.

The goal is to protect accumulated gains while allowing a position room to move.

## 5.7 Risk Management Engine

This is one of the most important modules.

Rules:

- Maximum risk per trade.
- Maximum daily loss.
- Maximum total exposure.
- Maximum exposure per symbol.
- Maximum number of open positions.
- Allowed instruments.
- Minimum liquidity requirements.
- Stale market-data rejection.
- Invalid price/quantity rejection.
- Duplicate order prevention.
- Manual kill switch.

Risk checks must be deterministic.

AI must never override risk rules.

# 6. Unified AI Provider Architecture

The application should support multiple AI providers without changing the strategy engine.

Conceptual interface:

```python
from abc import ABC, abstractmethod

class AIProvider(ABC):

    @abstractmethod
    async def analyze(self, request):
        pass

    @abstractmethod
    def provider_name(self) -> str:
        pass
```

Initial implementations:

```text
AIProvider
    |
    +-- BrowserAssistedProvider
    |
    +-- OpenAIProvider (future)
```

## 6.1 Browser-assisted ChatGPT workflow

1. Backend prepares stock research data.
2. Application creates a structured research packet.
3. User opens ChatGPT and submits the packet.
4. ChatGPT returns a structured analysis.
5. User imports the response.
6. Backend validates the response.
7. UI displays the AI opinion alongside technical signals.

The app should support both Markdown and JSON exports.

Browser-assisted ChatGPT is a manual workflow initially, not an automatic API connection.

## 6.2 OpenAI API workflow

Later, implement an API-backed provider using the same interface.

The user can select the AI provider in settings.

API credentials must remain on the backend and never be exposed to Angular.

ChatGPT subscriptions and API usage are separate products and billing arrangements. We do not need API billing for the initial version.

## 6.3 AI analysis response

Use a validated structure similar to:

```json
{
  "symbol": "NVDA",
  "market": "US",
  "action": "WATCH",
  "trend": "BULLISH",
  "entry_zone": {
    "low": 0,
    "high": 0
  },
  "invalidation_level": 0,
  "sell_assessment": "HOLD",
  "confidence": 0,
  "risks": [],
  "reasoning": [],
  "timestamp": ""
}
```

These values are illustrative placeholders, not actual trading recommendations.

AI confidence is an assessment score, not a calibrated probability of profit.

# 7. Broker Integration

Use a broker abstraction.

Conceptual interface:

```python
class BrokerAdapter:

    async def get_account(self):
        pass

    async def get_positions(self):
        pass

    async def preview_order(self, order):
        pass

    async def place_order(self, order):
        pass

    async def cancel_order(self, order_id):
        pass

    async def get_order_status(self, order_id):
        pass
```

Start with the [official INDmoney API](https://api-docs.indstocks.com/getting-started/) for read-only holdings. Use the signed-in broker website to generate an access token and enter it locally as `INDMONEY_ACCESS_TOKEN` in the root `.env`. The [broker authentication guide](https://api-docs.indstocks.com/global/authentication/) explains token rotation and coverage for Indian and Global Stocks.

For historical data beyond API coverage, use manually downloaded [INDmoney reports](https://www.indmoney.com/features/tax-centre) and keep them under ignored `.local/`. Verify market coverage, terms, rate limits, and authentication before implementing a broker adapter. Live orders require explicit approval, risk checks, and validated order reconciliation.

# 8. Trading Modes

The platform must support four distinct modes.

## Mode 1 — Research

- Scan instruments.
- Calculate indicators.
- Generate potential signals.
- Display AI analysis.
- No simulated or live orders.

## Mode 2 — Paper Trading

- Simulate orders.
- Simulate fills.
- Account for estimated fees and slippage.
- Track portfolio performance.
- Compare strategy results.

## Mode 3 — Approval-Based Trading

- Generate a proposed order.
- Display symbol, side, quantity, price and order type.
- Display estimated exposure and risk.
- User explicitly approves.
- Backend revalidates the order before submission.

## Mode 4 — Live Trading

Disabled by default.

Enable only after:

- Broker integration is officially verified.
- Paper trading has been validated.
- Risk limits are configured.
- Duplicate order protection works.
- Order reconciliation is tested.
- Audit logs are available.
- Kill switch is implemented.

No scheduled job or AI provider may independently submit a live order.

# 9. MongoDB Collections

Initial collection design:

| Collection | Purpose |
|---|---|
| users | Local user configuration |
| settings | Application and market settings |
| instruments | Symbol metadata |
| watchlists | User watchlists |
| quotes | Selected market snapshots |
| candles | Historical/intraday candle data, if stored |
| portfolios | Portfolio metadata |
| positions | Current and historical positions |
| signals | Generated buy/sell signals |
| strategies | Strategy configurations |
| ai_analyses | AI research results |
| paper_orders | Simulated orders |
| orders | Broker order records |
| trades | Executed trade records |
| approvals | User approval history |
| risk_events | Risk alerts and rejected actions |
| audit_logs | Important application actions |

Use indexes for frequently queried fields such as symbol, market, timestamp, portfolio and order status.

Avoid storing unlimited market history in MongoDB without a retention and storage strategy.

# 10. Initial REST API Design

```text
GET    /api/health

GET    /api/watchlists
POST   /api/watchlists
DELETE /api/watchlists/{id}

GET    /api/market/quotes
GET    /api/market/candles

GET    /api/portfolio
GET    /api/positions

POST   /api/scanner/run
GET    /api/scanner
GET    /api/signals

GET    /api/positions/monitor

POST   /api/ai/research-packet
POST   /api/ai/import-analysis

GET    /api/paper/orders
POST   /api/paper/orders

GET    /api/orders/pending-approval
POST   /api/orders/{id}/approve
POST   /api/orders/{id}/reject

GET    /api/settings
PUT    /api/settings
```

These are proposed routes. Implement only the routes required by each development phase.

# 11. Security and Reliability

- Keep secrets in `.env` or a secure secret store.
- Commit only `.env.example`.
- Never expose broker credentials to Angular.
- Protect API endpoints with authentication before remote access.
- Use HTTPS for any remote deployment.
- Validate all incoming API data.
- Validate AI responses.
- Use order idempotency keys.
- Reconcile broker order status after submission.
- Log approvals, rejections and execution results.
- Do not log passwords, tokens or sensitive credentials.
- Implement a kill switch.
- Back up MongoDB.
- Prevent two machines from running the same scheduler simultaneously.

# 12. MacBook and iMac Development Strategy

## MacBook

Primary development machine:

- Git operations.
- Angular development server.
- FastAPI development server.
- Unit tests.
- Feature development.
- Local debugging.

## iMac

Potential always-on runtime:

- Validated backend.
- MongoDB.
- Scheduled scans.
- Notifications.
- Dashboard access on the local network if secured.

Start with the entire stack running locally on the MacBook.

Move scheduled execution to the iMac only after the application is stable.

Use Git for source synchronization. Do not synchronize `.env`, database files or broker credentials through Git.

Only one machine should run the scheduler at a time. Use a lock or database-backed lease to prevent duplicate jobs.

# 13. Hosting Strategy

Start local-first and avoid unnecessary monthly costs.

GitHub:

- Source code.
- Issues.
- Documentation.
- Version control.

GitHub Pages:

- Can host a static Angular frontend.
- Cannot run FastAPI or MongoDB.

Local runtime:

- FastAPI on MacBook or iMac.
- MongoDB Community Edition.
- Angular served locally.

Future hosting:

- Consider a separate frontend and backend deployment only when remote access is required.
- Secure the backend and database.
- Never expose MongoDB directly to the public internet.

# 14. Development Roadmap

## Phase 0 — Repository Foundation

- [x] Add project documentation and root `AGENTS.md`.
- [x] Configure `.gitignore` and add `.env.example`.
- [x] Scaffold Angular 22 with Bootstrap and a FastAPI backend.
- [x] Wire the Angular dev proxy to health and sample watchlist endpoints.
- [x] Verify the Angular build, API tests, and local dashboard against FastAPI. See the [local development guide](local-development.md) for validation commands.

**Deliverable:** A local Angular and FastAPI scaffold with a clearly labeled sample watchlist.

## Phase 1 — Persistent Watchlists and Market Data

- [x] Add an eager landing page and a lazy-loaded watchlist route. Verify both locally with the sample-data API.
- [x] Install local MongoDB and verify it responds to a shell ping.
- [x] Connect FastAPI to MongoDB and verify application connectivity.
- [x] Define instrument and quote schemas and provide sample market data.
- [x] Build MongoDB-backed watchlist add/remove APIs.
- [x] Add symbol management to the dashboard.
- [x] Verify entries persist across reloads and display market, currency, source, and quote timestamps.

**Deliverable:** Manage a persistent watchlist and view sample market data.

## Phase 2 — Indicators

- [x] Implement EMA 20/50/200, RSI 14, MACD 12/26/9, ATR 14, and relative volume against the previous 20 bars.
- [x] Add calculation and API tests.
- [x] Add a lazy-loaded indicator page from the watchlist.
- [ ] Implement VWAP when an intraday candle provider is available.

**Deliverable:** Technical analysis for watchlist symbols.

## Phase 3 — Buy Scanner

- [x] Show current watchlist signals from the sample-data scanner API, with reasons and links to indicators.
- [ ] Define strategy configuration.
- [ ] Implement trend detection.
- [ ] Implement momentum confirmation.
- [ ] Implement volume confirmation.
- [ ] Identify support/resistance candidates.
- [ ] Generate buy/watch/no-trade candidates.
- [ ] Calculate invalidation levels.

**Deliverable:** Explainable potential buy opportunities.

**Frontend previews:** Positions shows sample holdings and trailing stops. Paper trading includes an in-session order preview, demo order limit, and approval or rejection. Research exports a Markdown request. Integrations shows the data feed, read-only INDmoney, and live trading status. Work on each backend follows the phases below.

## Phase 4 — Sell Monitor and Trailing Stops

- [ ] Import or maintain portfolio positions.
- [ ] Track entry price and quantity.
- [ ] Track highest price since entry.
- [ ] Implement ATR-based trailing-stop calculations.
- [ ] Detect trend deterioration.
- [ ] Generate HOLD/PARTIAL_SELL/EXIT proposals.
- [ ] Build position-monitoring UI.
- [ ] Add notifications for important changes.

**Deliverable:** Monitor existing positions and potential exits.

## Phase 5 — Risk Engine and Paper Trading

- [ ] Configure maximum trade risk.
- [ ] Configure maximum daily loss.
- [ ] Configure exposure limits.
- [ ] Implement position sizing.
- [ ] Implement duplicate-order protection.
- [ ] Implement paper order lifecycle.
- [ ] Simulate fills, fees and slippage.
- [ ] Implement backtesting.
- [ ] Display paper-trading performance.

**Deliverable:** Test trading strategies without real capital.

## Phase 6 — AI Research

- [ ] Define AI provider interface.
- [ ] Define Pydantic AI response schema.
- [ ] Implement research packet generation.
- [ ] Add Markdown export.
- [ ] Add JSON export/import.
- [ ] Add browser-assisted ChatGPT workflow.
- [ ] Validate imported analysis.
- [ ] Display AI analysis alongside technical signals.
- [ ] Add disabled OpenAI API provider implementation.

**Deliverable:** AI-assisted research with a consistent provider interface.

## Phase 7 — Approval Workflow

- [ ] Create order preview.
- [ ] Display proposed quantity and price.
- [ ] Display risk and exposure.
- [ ] Add approve/reject actions.
- [ ] Revalidate all risk constraints at approval time.
- [ ] Record approval audit history.
- [ ] Add kill switch.

**Deliverable:** Safe approval workflow, initially using paper orders.

## Phase 8 — Broker Integration

- [ ] Verify account-level INDmoney API access and terms.
- [ ] Validate read-only holdings before implementing order submission.
- [ ] Confirm supported instruments and order types.
- [ ] Implement broker adapter.
- [ ] Implement order-status checks.
- [ ] Implement order reconciliation.
- [ ] Test with the broker's supported safe environment, if available.
- [ ] Validate failure and retry behavior.
- [ ] Keep live trading disabled until all checks pass.

**Deliverable:** Verified broker integration with explicit user approval.

## Phase 9 — Runtime and Improvements

- [ ] Configure iMac runtime.
- [ ] Add single-scheduler protection.
- [ ] Add notifications.
- [ ] Add logging and monitoring.
- [ ] Add backup and recovery.
- [ ] Evaluate Redis/Celery if required.
- [ ] Improve strategy analytics.
- [ ] Add more broker and market-data providers where officially supported.

**Deliverable:** Stable local-first trading platform.

# 15. First Implementation Milestone

Phase 0 is the first commit. Angular requests `/api/health` and `/api/watchlists` from FastAPI and displays the sample watchlist. The scaffold requires no database or broker credentials. Run the checks in the [local development guide](local-development.md) and document any blocked checks before committing. MongoDB and watchlist management follow in Phase 1.

# 16. Architecture Decisions

| Decision | Selected approach |
|---|---|
| Git repository | Single monorepo |
| Repository name | marketpilot |
| Frontend | Angular 22 |
| CSS framework | Bootstrap 5 |
| Backend | Python |
| API framework | FastAPI |
| Database | MongoDB Community |
| Initial deployment | Local-first |
| AI provider | Browser-assisted ChatGPT |
| Future AI provider | OpenAI API |
| Background jobs | APScheduler initially |
| Broker integration | Adapter pattern |
| First trading mode | Paper trading |
| Live execution | Explicit approval |
| Cloud hosting | Defer |
| Paid API subscriptions | Defer |

---

## Final Principle

Build MarketPilot as a reliable research and risk-management platform first, not as an automatic order-placement bot.

The priority is:

**Data quality → Technical analysis → Buy/Sell signals → Risk management → AI research → Backtesting → Paper trading → Approval workflow → Live trading.**

Every phase should have working functionality and tests before moving to the next phase.
