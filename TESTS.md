# Bukti Uji Lokal — Prak 11 FastAPI

Diuji di local machine (VM Muse) pada 9 Des 2026, Python 3.12.3, FastAPI 0.166.0,
`fastapi dev main.py` di http://127.0.0.1:8000, Next.js 15.5.29 di http://localhost:3000.
NIM 124140055, A=5, batas bawaan 10, `X-Kunci: rahasia-124140055`.

- `GET /` → 200 `{"pesan":"API KRS berjalan"}`
- `GET /matkul` → 200, 4 item
- `GET /matkul?sks=3` → 200, 3 item bersks 3
- `GET /matkul?batas=2` → 200, 2 item
- `GET /matkul/IF25-22014` → 200
- `GET /matkul/XXX` → 404 `{"detail":"Mata kuliah tidak ditemukan"}`
- `GET /halo/Settiani` → `{"pesan":"Halo, Settiani! Selamat datang di API KRS"}`
- `GET /matkul?sks=tiga` → 422, `loc ["query","sks"]`,
  `msg "Input should be a valid integer, unable to parse string as an integer"`, `input "tiga"`
- `POST /matkul` tanpa `X-Kunci` → 401 `{"detail":"X-Kunci salah atau tidak ada"}`
- `POST /matkul` `IF25-22020` → 201
- `POST /matkul` kode sama → 409 `{"detail":"Kode mata kuliah sudah ada"}`
- `POST` tanpa nama → 422 `loc ["body","nama"]`, `msg "Field required"`
- `POST` sks `"tiga"` → 422 `loc ["body","sks"]`, int_parsing
- `POST` sks 99 dan sks 9 → 422 `loc ["body","sks"]`,
  `msg "Input should be less than or equal to 6"`
- `POST` kode `"IF"` → 422 `loc ["body","kode"]`,
  `msg "String should match pattern '^IF\\d{2}-\\d{5}$'"`
- `PUT /matkul/IF25-22020` → 200, nama berubah
- `PUT /matkul/ZZZ` → 404
- `DELETE /matkul/IF25-22020` → 204 No Content; diulang → 404
- CORS preflight `Origin: http://localhost:3000` → 200,
  `access-control-allow-origin: http://localhost:3000`
- `GET /docs` → 200
- Next.js `npm run build` → Compiled successfully; `npm run start` di :3000
  menampilkan "Mata kuliah" dan formulir "Tambah mata kuliah".
