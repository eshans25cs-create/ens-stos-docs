# 📚 ENS STOS — Standalone Interactive QR Documentation & Web Portal

This is the official, standalone web documentation service for the **ENS Smart Transportation Operating System (ENS STOS)** developed for **Sai Vidya Institute of Technology (SVIT)**.

---

## 🚀 Free Render Deployment Instructions

1. Create a free account on [Render.com](https://render.com).
2. Click **New +** -> **Web Service**.
3. Select your GitHub repository containing this `ens-stos-docs` code.
4. Render will auto-detect `render.yaml` or you can manually enter:
   - **Build Command**: `pip install -r requirements.txt && python generate_pdf.py`
   - **Start Command**: `gunicorn app:app`
5. Click **Create Web Service**. Your permanent, free HTTPS URL (e.g. `https://ens-stos-docs.onrender.com`) will be generated instantly!

---

## 📄 Generating the Printable PDF
To re-generate the A4 PDF locally:
```bash
python generate_pdf.py
```
This produces `ENS_STOS_Printable_Project_Documentation.pdf` with permanent QR codes anchored strictly at the top-right corner of each page.
