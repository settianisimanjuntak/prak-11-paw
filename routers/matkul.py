"""Router /matkul — Prak 11 FastAPI.

Nama: Settiani Simanjuntak
NIM: 124140055
A = digit terakhir NIM = 5  -> batas bawaan GET /matkul = 5 + A = 10
B = digit kedua dari belakang = 5
X-Kunci pengayaan = "rahasia-124140055"
"""

from fastapi import APIRouter, Depends, Header, HTTPException, Response, status
from pydantic import BaseModel, Field

router = APIRouter(prefix="/matkul", tags=["Mata kuliah"])

# Data masih di list Python; hilang saat server dimatikan (P12 -> PostgreSQL).
DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]

BATAS_BAWAAN = 10  # 5 + A, A = 5
KUNCI_RAHASIA = "rahasia-124140055"


class MatkulIn(BaseModel):
    """Body untuk POST dan PUT."""

    kode: str = Field(
        ...,
        pattern=r"^IF\d{2}-\d{5}$",
        description="Kode berpola IF00-00000, contoh IF25-22014",
        examples=["IF25-22014"],
    )
    nama: str = Field(..., min_length=3, description="Nama minimal 3 huruf")
    sks: int = Field(..., ge=1, le=6, description="SKS 1 sampai 6")


class MatkulOut(MatkulIn):
    """Respons server: sama dengan MatkulIn (kode, nama, sks)."""


def wajib_kunci(x_kunci: str | None = Header(default=None, alias="X-Kunci")):
    """Dependency pengayaan: POST, PUT, DELETE wajib header X-Kunci."""
    if x_kunci != KUNCI_RAHASIA:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="X-Kunci salah atau tidak ada",
        )


def _cari(kode: str) -> dict | None:
    for item in DATA:
        if item["kode"] == kode:
            return item
    return None


# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A = 10).
# Didefinisikan sebelum /{kode} supaya /matkul tidak ditangkap sebagai kode.
@router.get("", response_model=list[MatkulOut])
def daftar_matkul(sks: int | None = None, batas: int = BATAS_BAWAAN):
    hasil = DATA
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:batas]


# TODO 2: GET /matkul/{kode}, 404 bila tidak ada.
@router.get("/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    matkul = _cari(kode)
    if matkul is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mata kuliah tidak ditemukan",
        )
    return matkul


# TODO 3: POST /matkul (201, 409 bila kode sudah ada).
@router.post(
    "",
    response_model=MatkulOut,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(wajib_kunci)],
)
def tambah_matkul(body: MatkulIn):
    if _cari(body.kode) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Kode mata kuliah sudah ada",
        )
    DATA.append(body.model_dump())
    return body


# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204).
@router.put(
    "/{kode}",
    response_model=MatkulOut,
    dependencies=[Depends(wajib_kunci)],
)
def ubah_matkul(kode: str, body: MatkulIn):
    matkul = _cari(kode)
    if matkul is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mata kuliah tidak ditemukan",
        )
    # Kode kunci adalah kode di path; yang diubah nama dan SKS.
    matkul["nama"] = body.nama
    matkul["sks"] = body.sks
    return matkul


@router.delete(
    "/{kode}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(wajib_kunci)],
)
def hapus_matkul(kode: str):
    matkul = _cari(kode)
    if matkul is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mata kuliah tidak ditemukan",
        )
    DATA.remove(matkul)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
