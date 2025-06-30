# My First AI Agent

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-API-green.svg)](https://platform.openai.com/)

## Deskripsi Proyek

Proyek ini adalah implementasi agen AI sederhana menggunakan bahasa pemrograman Python dan OpenAI API. Agen ini mampu menjawab pertanyaan interaktif melalui terminal. Ini adalah proyek awal untuk memahami cara mengintegrasikan model bahasa besar (LLM) ke dalam aplikasi kustom.

## Fitur

-   **Interaksi Interaktif:** Pengguna dapat mengajukan pertanyaan langsung di terminal.
-   **Integrasi API:** Menggunakan pustaka resmi `openai` untuk berkomunikasi dengan model GPT-4o-mini.
-   **Manajemen Kunci Aman:** Menggunakan file `.env` untuk menyimpan kunci API secara aman.
-   **Kode yang Terstruktur:** Dibuat dengan fungsi yang jelas dan mudah dipahami.

## Cara Menggunakan

### Prasyarat

Pastikan Anda memiliki hal-hal berikut terinstal di komputer Anda:
-   **Python 3.8+**
-   **pip** (manajer paket Python, biasanya sudah terinstal bersama Python)

### Langkah-langkah

1.  **Clone Repositori:**
    Buka terminal dan unduh proyek ini:
    ```bash
    git clone [https://github.com/Marfelcrisly/MyFirstAIAgent.git](https://github.com/Marfelcrisly/MyFirstAIAgent.git)
    cd MyFirstAIAgent
    ```

2.  **Instal Dependensi:**
    Instal pustaka Python yang dibutuhkan:
    ```bash
    pip install -r requirements.txt
    ```
    *Catatan: Anda perlu membuat file `requirements.txt` terlebih dahulu.*

3.  **Konfigurasi API Key:**
    Buat file bernama `.env` di direktori utama proyek dan tambahkan baris ini. **Ganti `YOUR_API_KEY` dengan kunci API Anda dari [platform.openai.com](https://platform.openai.com/).**
    ```
    OPENAI_API_KEY="YOUR_API_KEY"
    ```
    **JANGAN BAGIKAN KUNCI API ANDA!**

4.  **Jalankan Aplikasi:**
    Jalankan skrip Python dari terminal:
    ```bash
    python main.py
    ```

5.  **Berinteraksi:**
    Anda dapat mulai mengetik pertanyaan di terminal. Ketik `keluar` untuk mengakhiri sesi.

## Lisensi

Proyek ini berada di bawah lisensi MIT. Lihat file `LICENSE` (jika ada) untuk detailnya.