"""API KRS — Prak 11 FastAPI.

Nama: Settiani Simanjuntak, NIM: 124140055 (A=5, B=5, batas bawaan 10).
Jalankan: fastapi dev main.py  ->  http://localhost:8000 , docs di /docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.matkul import router as matkul_router

app = FastAPI(title="API KRS")

# Tingkat 3: CORS untuk frontend Next.js P7 di http://localhost:3000.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pengayaan: endpoint /matkul dipindah ke routers/matkul.py (APIRouter).
app.include_router(matkul_router)


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/halo/{nama}")
def sapa(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS"}
