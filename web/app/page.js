"use client";

import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const API = "http://localhost:8000";
// POST/PUT/DELETE pengayaan wajib header ini (NIM 124140055).
const KUNCI = "rahasia-124140055";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [memuat, setMemuat] = useState(true);
  const [gagal, setGagal] = useState("");
  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("");
  // Pesan error per kolom, dari detail respons 422 FastAPI.
  const [errorKolom, setErrorKolom] = useState({});
  const [pesan, setPesan] = useState("");

  async function muat() {
    setMemuat(true);
    setGagal("");
    try {
      const res = await fetch(`${API}/matkul`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      setMatkul(await res.json());
    } catch (e) {
      setGagal(`Gagal memuat data: ${e.message}`);
    } finally {
      setMemuat(false);
    }
  }

  useEffect(() => {
    muat();
  }, []);

  async function tambah(e) {
    e.preventDefault();
    setErrorKolom({});
    setPesan("");
    const res = await fetch(`${API}/matkul`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Kunci": KUNCI,
      },
      body: JSON.stringify({ kode, nama, sks: Number(sks) }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      if (Array.isArray(err.detail)) {
        // Tampilkan detail[0].msg, dan pesan tiap kolom di dekat kolomnya.
        const perKolom = {};
        for (const d of err.detail) {
          perKolom[d.loc.at(-1)] = d.msg;
        }
        setErrorKolom(perKolom);
        setPesan(err.detail[0].msg);
      } else {
        setPesan(typeof err.detail === "string" ? err.detail : `Gagal (${res.status})`);
      }
      return;
    }
    setPesan("Mata kuliah berhasil ditambahkan (201).");
    setKode("");
    setNama("");
    setSks("");
    muat();
  }

  const totalSks = matkul.reduce((n, m) => n + m.sks, 0);

  return (
    <main>
      <h1>Mata kuliah</h1>
      <p>Total SKS: {totalSks}</p>
      {memuat && <p>Memuat...</p>}
      {gagal && <p role="alert">{gagal}</p>}
      {matkul.map((m) => (
        <KartuMatkul key={m.kode} kode={m.kode} nama={m.nama} sks={m.sks} />
      ))}

      <h2>Tambah mata kuliah</h2>
      <form onSubmit={tambah}>
        <label>
          Kode
          <input value={kode} onChange={(e) => setKode(e.target.value)} placeholder="IF25-22014" />
          {errorKolom.kode && <span role="alert">{errorKolom.kode}</span>}
        </label>
        <label>
          Nama
          <input value={nama} onChange={(e) => setNama(e.target.value)} placeholder="Pengembangan Aplikasi Web" />
          {errorKolom.nama && <span role="alert">{errorKolom.nama}</span>}
        </label>
        <label>
          SKS
          <input value={sks} onChange={(e) => setSks(e.target.value)} type="number" placeholder="3" />
          {errorKolom.sks && <span role="alert">{errorKolom.sks}</span>}
        </label>
        <p>
          <button type="submit">Tambah</button>
        </p>
        {pesan && <p role="alert">{pesan}</p>}
      </form>
    </main>
  );
}
