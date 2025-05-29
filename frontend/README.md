# Frontend

This directory contains the **React 18** single‑page application.

---

## 1 · Technology Stack

| Category | Library / Tool | Purpose |
|----------|----------------|---------|
| Core | React 18 | Component framework |
| Styling | Chakra UI | Accessible UI components |
| Animation | Framer Motion | Declarative animations |
| Charts | ApexCharts + react‑apexcharts | Rich data visualisation |
| State Helpers | immer / use‑immer | Immutable state management |
| Drag & Drop | react‑beautiful‑dnd | Re‑orderable lists |
| Markdown | react‑markdown, simplemde | Render & edit markdown |
| Form Validation | yup | Schema‑based validation |
| Testing | RTL + Jest | Unit & component tests |


---

## 2 · Prerequisites

| Requirement | Minimum Version | Notes |
|-------------|-----------------|-------|
| **Node.js** | 18 LTS | CRA 5 supports Node ≥14; Node 18 is recommended |
| **npm**     | 8.x (bundled) | Package manager for scripts & dependencies |

> **Tip :** Manage multiple Node versions with [`nvm`](https://github.com/nvm-sh/nvm)

---

## 3 · Configuration

Create a **`.env`** file inside `frontend/`:

```bash
# .env
REACT_APP_DJANGO_HOST=http://localhost:8000
```

Only variables prefixed with `REACT_APP_` are injected at build time by Create React App.

---

## 4 · Installation

```bash
cd frontend
npm install --legacy-peer-deps
```

---

## 5 · npm Scripts

### Core scripts

| Script | Command |
|--------|---------|
| `start` | `react-scripts start` |
| `build` | `react-scripts build` |
| `test` | `react-scripts test` |
| `eject` | `react-scripts eject` |

---

## 6 · Development Workflow

1. **Start** the dev server with hot reload:

   ```bash
   npm start
   ```

   Opens <http://localhost:3000>. 
   Changes under `src/` trigger instant refresh.

2. **Run tests** continuously:

   ```bash
   npm test
   ```

3. **Build** for production:

   ```bash
   npm run build
   ```

   Optimised files are emitted to `build/` and can be served by any static host like Nginx or Apache.