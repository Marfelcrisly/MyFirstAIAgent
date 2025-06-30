# main.py

# Import pustaka yang dibutuhkan
import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. Muat (load) kunci API dari file .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Inisialisasi klien OpenAI dengan API key
if api_key is None:
    raise ValueError("API key tidak ditemukan. Pastikan Anda sudah membuat file .env.")

client = OpenAI(api_key=api_key)

# 2. Fungsi utama untuk berinteraksi dengan model AI
def ask_ai_agent(prompt, role="Anda adalah agen AI yang ramah dan membantu."):
    """
    Mengirimkan prompt ke model AI dengan role (peran) tertentu dan mengembalikan respons.
    """
    print(f"Agen AI sedang memproses pertanyaan: '{prompt}'...")
    try:
        # Kirim permintaan ke API OpenAI
        response = client.chat.completions.create(
            model="gpt-4o-mini", # Anda bisa coba model 'gpt-4o-mini' atau 'gpt-3.5-turbo'
            messages=[
                {"role": "system", "content": role},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7 # Mengatur kreativitas jawaban (0.0-1.0)
        )
        
        # Ekstrak konten dari respons
        ai_response = response.choices[0].message.content
        return ai_response
    
    except Exception as e:
        # Tangani jika ada error
        print(f"Terjadi error: {e}")
        return "Maaf, saya tidak bisa memproses permintaan Anda saat ini."

# 3. Jalankan agen AI dalam mode interaktif
if __name__ == "__main__":
    print("Selamat datang di Agen AI Anda!")
    print("Ketik 'keluar' untuk mengakhiri percakapan.")
    
    while True:
        user_input = input("\nAnda: ")
        
        if user_input.lower() == 'keluar':
            print("Sampai jumpa!")
            break
            
        # Panggil fungsi untuk mendapatkan respons dari AI
        ai_response = ask_ai_agent(user_input)
        print(f"Agen AI: {ai_response}")

# 4. Keterangan:
# - os: Untuk berinteraksi dengan sistem operasi (misalnya, mengambil variabel lingkungan).
# - dotenv: Untuk membaca file .env.
# - openai: Pustaka Python untuk mengakses API OpenAI.