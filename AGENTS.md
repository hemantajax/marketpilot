# MarketPilot repository instructions

- Use [the roadmap](docs/plan.md) to check milestone scope and keep project documentation in `docs/`.
- Keep the dashboard focused on watchlist activity and items that need attention. Use `ng generate` for Angular scaffolding. Use standalone Angular components and Bootstrap for the UI, and FastAPI response models for API contracts.
- Load the landing page eagerly and lazy-load feature routes. Keep feature-specific components, services, utilities, and constants with their feature. Move code to `shared/` when multiple features use it.
- Follow [the local development guide](docs/local-development.md) for setup and startup. Run `npm run build` in `frontend/dashboard` and `uv run --locked pytest` in `backend/api`. Smoke-test the frontend against the API when changing their integration.
- Keep credentials in the ignored root `.env` and account exports in `.local/`. Commit placeholder values only. Keep secrets server-side and out of logs, frontend bundles, and test fixtures.
- Use sample data for automated checks. Future live orders require explicit user approval and backend risk checks.
