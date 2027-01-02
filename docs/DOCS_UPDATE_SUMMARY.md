# Project Update Summary

Updated January 2027 to reflect the current application and CI configuration.

## CI, build, and deployment

- Backend CI tests Python 3.12, 3.13, and 3.14, and runs Ruff.
- Frontend CI uses the checked-in Yarn lockfile and builds with Node.js 22 and 24.
- Docker CI builds and starts the Compose stack, then checks the API health endpoint.
- GitHub Pages builds and deploys `vue-client/dist` with the repository base path.
- Docker image publishing uses the `src` directory as its build context.

## API and database

- Production settings require a non-default secret of at least 32 characters and reject localhost CORS origins.
- Usernames, passwords, and note tags have explicit validation constraints.
- JWTs include issued-at and expiration claims.
- Registration handles uniqueness races; API error responses no longer expose internal exception messages.
- `/ping` returns `503` and logs the database failure when the database is unavailable.
- Note update/delete queries enforce ownership in the database.
- Alembic migration `bd23f6a8c3e1` adds the composite owner/deleted/created index.

## Frontend and local tooling

- API `401` responses clear saved authentication state.
- Corrupt saved user data is handled safely, and note search input is debounced.
- The frontend Docker image uses Node.js 24 and Yarn.
- Backend requirements contain direct runtime dependencies rather than a full transitive freeze.
- Local startup uses portable POSIX shell virtual-environment activation.

## Validation performed

- Backend suite: 39 tests passed.
- Ruff: passed.
- Vue production build: passed.
- Docker Compose configuration: valid.
- Workflow YAML: parsed successfully.
- Alembic: one migration head, `bd23f6a8c3e1`.
