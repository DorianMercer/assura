# Architecture

`assura.db` is the repository layer; `services` holds the rules - underwriting
(risk-factor premium rating), the claims settlement waterfall, and billing - and
depends only on `db`; `web` and `cli` are thin. Services are unit/integration
tested on in-memory SQLite.
