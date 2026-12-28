# Stack Packs

Load one primary stack pack. Add backend or web pack only when task crosses that boundary.

| Pack | Use when |
| --- | --- |
| `web.md` | Generic web frontend |
| `backend.md` | Generic API, worker, database backend |
| `nextjs-commerce.md` | Next.js store, checkout, product pages, admin |
| `python-api.md` | FastAPI, Django, Flask, Python worker |
| `mobile.md` | React Native, Expo, native mobile |

Rules:

- Discover real commands from manifests. Do not invent scripts.
- Stack pack does not override core safety rules.
- Framework entry files are protected in dead code audit.
- Money, auth, permission, and stock decisions stay on server.
