Proyek AI Neuron - Backend API
Proyek ini adalah eksperimen awal untuk membangun backend API berbasis AI menggunakan FastAPI. Ini adalah "Pintu Ajaib" untuk mengintegrasikan sistem cerdas dengan aplikasi web.

🚀 Deskripsi
Backend ini dibuat sebagai persiapan PKL di PT Neuron. Fungsinya adalah menerima request data dari user, melakukan validasi, dan memberikan respons yang terstruktur agar bisa digunakan oleh aplikasi lain.

🛠️ Tech Stack
Python (Bahasa utama)

FastAPI (Framework API berperforma tinggi)

Uvicorn (Server untuk menjalankan aplikasi)

Pydantic (Validasi data otomatis)

📋 Fitur Utama
Endpoint /: Status cek server dasar.

Endpoint /status: Informasi status sistem.

Endpoint /ask-ai: Endpoint POST untuk menerima input user_name dan task lalu memprosesnya.

💻 Cara Menjalankan
Clone repositori ini:

Bash
git clone https://github.com/Abeyyyyyy/proyek-ai-neuron.git
cd proyek-ai-neuron
Buat Virtual Environment:

Bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
Install dependencies:

Bash
pip install fastapi uvicorn
Jalankan server:

Bash
uvicorn main:app --reload
Akses dokumentasi otomatis di: http://127.0.0.1:8000/docs

Dibuat oleh Abey sebagai persiapan praktikum (PKL) di PT Neuron.
