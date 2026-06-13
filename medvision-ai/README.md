# MedVision AI – Portable X-ray Enhancement and Screening System

MedVision AI is a hackathon-grade, full-stack web platform that enhances the quality of
portable X-ray images (denoising, contrast enhancement, sharpening) and provides an
AI-assisted screening result (Normal / Possible Abnormality) using a MobileNetV2
transfer-learning model.

> ⚠️ **Disclaimer:** This tool is for screening assistance only and is **not** a medical
> diagnosis system. All outputs must be reviewed by a qualified radiologist/clinician.

---

## 1. Project Structure

```
medvision-ai/
├── backend/                # FastAPI backend (image processing + AI inference + PDF reports)
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── routes/         # API endpoints
│   │   ├── services/        # Business logic (enhancement, metrics, classifier, pdf, storage)
│   │   └── models/          # Pydantic schemas
│   ├── requirements.txt
│   ├── Procfile
│   └── render.yaml
├── frontend/                # React + Tailwind CSS frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── api/
│   ├── package.json
│   └── vite.config.js
├── model/                   # Model training / inference scripts (MobileNetV2)
│   ├── dataset_prep.py
│   ├── train_model.py
│   ├── inference.py
│   └── model_config.py
├── dataset/                 # Sample NIH Chest X-ray dataset (instructions only)
├── reports/                 # Generated PDF reports (output)
├── docs/                    # Deployment docs
└── README.md
```

---

## 2. Tech Stack

| Layer            | Technology                                |
|------------------|--------------------------------------------|
| Frontend         | React (Vite) + Tailwind CSS                 |
| Backend          | FastAPI (Python)                            |
| Image Processing | OpenCV + NumPy                              |
| AI Model         | MobileNetV2 (Transfer Learning, TensorFlow) |
| Dataset          | Random sample of NIH Chest X-ray Dataset    |
| Deployment       | GitHub + Vercel (frontend) + Render (backend)|

---

## 3. Features

1. Upload up to 20 X-ray images (JPEG/PNG/DICOM-exported PNG).
2. Enhancement pipeline: resize → grayscale → Non-Local Means Denoising → CLAHE →
   Unsharp Masking → save enhanced image.
3. Side-by-side comparison viewer with zoom.
4. Quality metrics: SSIM, PSNR, processing time.
5. AI screening using MobileNetV2: **Normal** vs **Possible Abnormality** + confidence score.
6. AI Assistant panel that explains enhancement & classification results in plain language,
   with the mandatory disclaimer.
7. Dashboard: total images processed, average processing time, classification statistics.
8. PDF report generation (original + enhanced image, metrics, classification, timestamp).
9. Deployment-ready: GitHub repo layout, Vercel (frontend), Render (backend).

---

## 4. Running Locally (PyCharm)

### 4.1 Backend (FastAPI)

1. Open `medvision-ai/backend` as a project root in PyCharm (or open the whole repo and
   mark `backend` as "Sources Root").
2. Create a virtual environment:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. (Optional) Place a trained model at `backend/app/services/mobilenetv2_xray.h5`.
   If absent, the classifier service automatically falls back to a lightweight
   heuristic mock-classifier so the app still runs end-to-end.
4. Run the server (from `backend/`):
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
5. API docs available at `http://localhost:8000/docs`.

### 4.2 Frontend (React + Tailwind)

1. Open `medvision-ai/frontend` in a terminal.
2. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```
3. Create `.env` from `.env.example` and set:
   ```
   VITE_API_BASE_URL=http://localhost:8000
   ```
4. Run dev server:
   ```bash
   npm run dev
   ```
5. Open `http://localhost:5173`.

### 4.3 Model Training (optional)

1. Prepare a sample of the NIH Chest X-ray dataset under `dataset/images/` with a CSV
   label file (see `dataset/README.md`).
2. From `model/`:
   ```bash
   pip install -r ../backend/requirements.txt
   python dataset_prep.py
   python train_model.py
   ```
3. Trained model is saved to `model/output/mobilenetv2_xray.h5`. Copy it to
   `backend/app/services/mobilenetv2_xray.h5` for the API to use it.

---

## 5. Deployment

See [`docs/deployment.md`](docs/deployment.md) for full step-by-step instructions for
GitHub, Vercel (frontend) and Render (backend).

---

## 6. License & Disclaimer

This project is provided for educational / hackathon purposes only.
**It is NOT a certified medical device and must not be used for real clinical
diagnosis.**
