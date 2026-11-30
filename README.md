# PinCatch

A visual content operations tool for Pinterest-style campaigns, content calendars, assets, publishing workflows, and performance notes.

**Status:** Functional portfolio MVP scaffold with tenant-scoped records, account registration/login, configurable workflow transitions, related records, activity history, dashboard metrics, and responsive web UI. It is not represented as a hardened enterprise production service.

## Product scope

- Main workspace entity: **Campaign**.
- Lifecycle: draft, scheduled, published, paused, archived.
- Workflow actions: schedule, publish, pause, archive.
- Related modules: Pins, Social accounts, Creative assets, Performance snapshots.
- Domain fields: Channel (channel), Campaign goal (campaignGoal), Scheduled date (scheduledAt), Budget (budget), Destination URL (destinationUrl), Owner (owner).

## Stack

- Next.js 15 + React 19 + TypeScript + responsive CSS.
- NestJS 11 REST API with JWT authentication, validation, Helmet, and Swagger.
- MySQL 8.4 + Prisma 6.
- Tenant-scoped records, related items and activity events.

## Requirements

Node.js 20.19+ and npm 10+, Python 3.11+, Docker Desktop (or MySQL 8.4), and a terminal.

## Run locally

1. Copy `backend/.env.example` to `backend/.env` and `frontend/.env.example` to `frontend/.env.local`.
2. The MySQL port in `backend/.env.example` is preconfigured to match this project’s Docker port.
3. Start MySQL and the Python sidecar with Docker (recommended):

```bash
docker compose up -d mysql python
```

   Or, to run Python locally instead of Docker, start only MySQL with `docker compose up -d mysql`, then in a separate terminal run `npm run python:install` and `npm run python:dev`.

4. From the project root, install Node dependencies and start the web/API workspaces:

```bash
npm install
npm run db:generate
npm run db:migrate
npm run db:seed
npm run dev
```

- Web: http://localhost:3000
- API: http://localhost:4000/api
- Swagger: http://localhost:4000/api/docs
- Health: http://localhost:4000/api/health

Demo login: `demo@pincatch.local` / `ChangeMe123!` (local demo only; change it before exposing the app).

## Product-specific tools

Open the **Business tools** page in the web app to run a dedicated calculator for this product. Business calculations are served by the project-specific Python FastAPI service and called through the authenticated NestJS API. The TypeScript backend remains responsible for authentication and workspace access control.

## API overview

- `POST /api/auth/register`, `POST /api/auth/login`
- `GET /api/dashboard/summary`
- `GET /api/tools/catalog`, `POST /api/tools/execute` — product-specific calculator/analysis tool
- `GET/POST /api/records`
- `GET/PATCH/DELETE /api/records/:id`
- `POST /api/records/:id/actions`
- `GET/POST /api/records/:id/related`
- `PATCH/DELETE /api/records/related/:childId`

Authenticated endpoints require `Authorization: Bearer <accessToken>`. The server derives `orgId` from the verified JWT; it never accepts a browser-supplied workspace ID for data scoping.

## Quality commands

```bash
npm run lint
npm test
npm run build
npm run python:test
```

## Security and production notes

- Replace the development JWT secret with a random secret of at least 32 characters.
- Keep `.env` files out of Git.
- Configure HTTPS, secure cookies/token storage, email verification, password reset, audit retention, backups, monitoring, rate limits, and a security review before production.
- Demo data and credentials are not production defaults.

## Publish

Create an empty GitHub repository named `PinCatch` and run:

```bash
bash scripts/push-to-github.sh https://github.com/YOUR_USERNAME/PinCatch.git
```

## Python service

The domain tool is implemented in a dedicated FastAPI service under `python-service/`. The NestJS API authenticates the user and forwards the validated tool request to that private service.

## Reference and independence

Reference product: https://pincatch.com/. This repository is an independent portfolio implementation of similar problem areas and workflows. It is not affiliated with, endorsed by, or a copy of the reference company. No proprietary source code, logo, or private assets are included.

Pinterest integration: `POST /api/v1/pinterest/pins/inspect` uses Pinterest API v5 and a server-side `PINTEREST_ACCESS_TOKEN` with `pins:read`. It only returns media details for Pins available to the authenticated account. The service does not scrape private Pins, bypass access controls, or claim rights over third-party media.

## Pinterest authorization and tenant safety

This MVP uses a server-side Pinterest OAuth access token (`PINTEREST_ACCESS_TOKEN`) with the official Pinterest API v5 and `pins:read` scope. It does not scrape Pinterest pages or bypass private-Pin permissions. The token can only inspect Pins available to the connected Pinterest account (including shared-board access). The current environment-variable setup is a **single connected-account demo**; before enabling multiple customer workspaces, implement per-workspace OAuth connections and store each token encrypted against its workspace. Users must confirm they own the Pin or have permission to save/reuse its media.
