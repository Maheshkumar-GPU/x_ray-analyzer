# Deployment Guide - MedVision AI

This guide walks through pushing the project to GitHub, deploying the
**backend (FastAPI)** to **Render**, and deploying the **frontend
(React + Vite)** to **Vercel**.

---

## 1. Push to GitHub

From the `medvision-ai/` project root:

```bash
git init
git add .
git commit -m "Initial commit: MedVision AI hackathon project"
git branch -M main
git remote add origin https://github.com/<your-username>/medvision-ai.git
git push -u origin main
```

> Note: `dataset/images/`, `*.h5` model files, and runtime upload folders are
> excluded via `.gitignore`. Train the model separately (see `model/`
> scripts) and either commit the trained `.h5` to a release / Git LFS, or
> have Render fall back to the mock classifier (the app works either way).

---

## 2. Deploy the Backend to Render

### Option A - Using `render.yaml` (Blueprint)

1. Go to https://dashboard.render.com/
2. Click **New > Blueprint**.
3. Connect your GitHub repository.
4. Render will detect `backend/render.yaml` and configure the service
   automatically.
5. Set the environment variable `ALLOWED_ORIGINS` to your Vercel frontend
   URL (you can add this after the frontend is deployed, then redeploy).

### Option B - Manual Web Service

1. Go to https://dashboard.render.com/ -> **New > Web Service**.
2. Connect your GitHub repo and select it.
3. Configure:
   - **Root Directory:** `backend`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Add environment variable:
   - `ALLOWED_ORIGINS = https://<your-frontend>.vercel.app,http://localhost:5173`
5. Click **Create Web Service**. Render will build and deploy.
6. Once live, note the backend URL, e.g.
   `https://medvision-ai-backend.onrender.com`.
7. Verify it works: open `https://<your-backend>.onrender.com/docs`.

> **Model file:** If you trained a model (`model/output/mobilenetv2_xray.h5`),
> copy it to `backend/app/services/mobilenetv2_xray.h5` before pushing
> (or use Git LFS / a Render disk). If the file is absent, the API
> automatically uses a mock classifier so the deployment still works
> end-to-end.

---

## 3. Deploy the Frontend to Vercel

1. Go to https://vercel.com/ -> **Add New > Project**.
2. Import your GitHub repository.
3. Configure:
   - **Root Directory:** `frontend`
   - **Framework Preset:** Vite (auto-detected via `vercel.json`)
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`
4. Add environment variable:
   - `VITE_API_BASE_URL = https://<your-backend>.onrender.com`
5. Click **Deploy**.
6. Once deployed, note the frontend URL, e.g.
   `https://medvision-ai.vercel.app`.

---

## 4. Connect Frontend and Backend

1. Go back to the Render backend service settings.
2. Update `ALLOWED_ORIGINS` to include your live Vercel URL:
   ```
   ALLOWED_ORIGINS=https://medvision-ai.vercel.app,http://localhost:5173
   ```
3. Redeploy the backend (Render redeploys automatically on env var changes,
   or trigger a manual deploy).
4. Open the Vercel frontend URL and confirm:
   - Image upload + enhancement works (`/api/enhance`)
   - Dashboard loads stats (`/api/dashboard`)
   - PDF report downloads (`/api/report/{id}`)
   - AI Assistant explanations load (`/api/assistant/explain`)

---

## 5. Continuous Deployment

Both Render and Vercel automatically redeploy on every push to `main`
(or your configured branch). A typical workflow:

```bash
git add .
git commit -m "Update enhancement pipeline"
git push
```

Render rebuilds the backend; Vercel rebuilds the frontend - no manual
steps required after initial setup.

---

## 6. Local Development Recap

| Component | Command                                              | URL                          |
|-----------|-------------------------------------------------------|------------------------------|
| Backend   | `cd backend && uvicorn app.main:app --reload --port 8000` | http://localhost:8000/docs |
| Frontend  | `cd frontend && npm run dev`                           | http://localhost:5173        |

Set `frontend/.env` -> `VITE_API_BASE_URL=http://localhost:8000` for local
development.
