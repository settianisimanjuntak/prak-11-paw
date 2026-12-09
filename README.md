# Prak 11 PAW — Kerangka Kerja FastAPI

Nama: Settiani Simanjuntak
NIM: 124140055
Mata kuliah: IF25-22014 Pengembangan Aplikasi Web, Pertemuan 11
Sumber starter: `02 Hands-on/P11 - FastAPI - Hands-on/starter/` dari
https://github.com/informatika-itera/IF25-22014-Pengembangan-Aplikasi-Web.git

A = digit terakhir NIM = **5** (bukan 0, jadi tetap 5).
B = digit kedua dari belakang = **5**.
Batas bawaan `GET /matkul` = 5 + A = **10**.
Header pengayaan: `X-Kunci: rahasia-124140055`.

## Yang dikerjakan

- Tingkat 1: `GET /matkul` dengan query `sks` opsional dan `batas` bawaan 10,
  `GET /matkul/{kode}` 404 bila tidak ada, `GET /halo/{nama}`.
- Tingkat 2: model `MatkulIn` (kode berpola `IF00-00000`, nama minimal 3 huruf,
  SKS 1–6) dan `MatkulOut`, `POST /matkul` 201 / 409 bila kode sudah ada,
  `PUT /matkul/{kode}` 404 bila tidak ada, `DELETE /matkul/{kode}` 204.
- Tingkat 3: `CORSMiddleware` untuk `http://localhost:3000`, halaman Next.js
  di `web/` mengambil data dari `http://localhost:8000/matkul`, formulir
  mengirim POST dan menampilkan pesan 422 (`detail[0].msg`) di dekat kolom,
  serta pesan berhasil saat 201.
- Pengayaan: endpoint dipindah ke `routers/matkul.py` dengan
  `APIRouter(prefix="/matkul", tags=["Mata kuliah"])`. Dependency
  `wajib_kunci` mewajibkan header `X-Kunci: rahasia-124140055` untuk
  POST, PUT, dan DELETE, membalas 401 bila salah.

Data disimpan di list Python dan hilang saat server dimatikan (P12 memakai PostgreSQL).

## Menjalankan API

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev main.py
```

Buka http://localhost:8000/ (harus `{"pesan": "API KRS berjalan"}`)
dan http://localhost:8000/docs untuk Swagger UI.

Contoh uji (POST/PUT/DELETE wajib header `X-Kunci`):

```bash
curl "http://localhost:8000/matkul?sks=3"
curl http://localhost:8000/matkul/IF25-22014
curl http://localhost:8000/matkul/XXX
curl "http://localhost:8000/matkul?sks=tiga"   # 422
curl -X POST http://localhost:8000/matkul \
  -H "Content-Type: application/json" -H "X-Kunci: rahasia-124140055" \
  -d '{"kode":"IF25-22020","nama":"Jaringan Komputer","sks":3}'  # 201
```

## Menjalankan halaman KRS (Next.js P7)

```bash
cd web
npm install
npm run dev
```

Buka http://localhost:3000. Sebelum CORS dipasang, Console menampilkan
`Access to fetch at http://localhost:8000/ ... has been blocked by CORS policy`;
sesudah CORS dipasang, data dari `/matkul` tampil tanpa error CORS.
