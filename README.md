# 📘 Inventory Management App (Flask + Vue)

Dokumentasi lengkap aplikasi sederhana Inventory Management berbasis **Flask (Backend)** dan **Vue + Vite (Frontend)**.

---

## 📂 Struktur Project

```
project-root/
│
├── backend/          # Flask API (Python)
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── ...
│   └── run.py
│
└── frontend/         # Vue + Vite
    ├── src/
    │   ├── main.js
    │   ├── App.vue
    │   └── components/
    │       ├── StockForm.vue
    │       ├── StockList.vue
    │       └── Header.vue
    └── vite.config.js
```

---

## ⚙️ Cara Instalasi

### 1. Clone Repository
```bash
git clone <url-repository>
cd project-root
```

### 2. Setup Backend (Flask)
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

pip install -r requirements.txt
python run.py
```
Backend akan jalan di: **http://127.0.0.1:5000**

### 3. Setup Frontend (Vue + Vite)
```bash
cd frontend
npm install
npm run dev
```
Frontend akan jalan di: **http://localhost:5173**

---

## 🔗 Koneksi Frontend & Backend

- Frontend mengirim request `fetch()` ke **http://127.0.0.1:5000/stock**
- Backend Flask memberikan response JSON (GET, POST, DELETE)
- Data otomatis ditampilkan di `StockList.vue` dan bisa ditambah/edit lewat `StockForm.vue`

---

## 📊 Diagram Alur (Text)

```
[User] → (Vue Frontend)
   → StockForm.vue (input data)
   → fetch POST /stock → (Flask Backend)

[User] → (Vue Frontend)
   → StockList.vue (lihat data)
   → fetch GET /stock → (Flask Backend)

[User] → (Vue Frontend)
   → Klik Hapus di StockList
   → fetch DELETE /stock/<id> → (Flask Backend)
```

---

## 🧪 Cara Testing di Postman

### 1. GET Semua Data Stock
- **Method:** GET  
- **URL:** `http://127.0.0.1:5000/stock`  
- **Headers:** `Content-Type: application/json`

### 2. POST Tambah Data Stock
- **Method:** POST  
- **URL:** `http://127.0.0.1:5000/stock`  
- **Headers:** `Content-Type: application/json`  
- **Body (Raw JSON):**
```json
{
  "id": 1,
  "nama": "Keyboard",
  "jumlah": 10
}
```

### 3. POST Update Data Stock via ID
- **Method:** POST  
- **URL:** `http://127.0.0.1:5000/stock/1`  
- **Headers:** `Content-Type: application/json`  
- **Body (Raw JSON):**
```json
{
  "nama": "Keyboard Mechanical",
  "jumlah": 15
}
```

### 4. DELETE Hapus Data Stock via ID
- **Method:** DELETE  
- **URL:** `http://127.0.0.1:5000/stock/1`  

---

## 🚀 Alur Kerja Aplikasi
1. User input data di **StockForm.vue** → dikirim ke backend via `fetch POST`.
2. Backend menyimpan/mengupdate data ke memory (list sementara).
3. **StockList.vue** otomatis menampilkan data hasil `fetch GET`.
4. Jika user hapus data → frontend kirim `fetch DELETE` ke backend.

---

## ✅ Ringkasan
- Backend: Flask REST API (GET, POST, DELETE)
- Frontend: Vue (StockForm + StockList)
- Komunikasi data via JSON
- Postman bisa dipakai untuk test endpoint langsung

