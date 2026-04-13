# Face Recognized - Sistem Pengenalan Wajah Real-time

Proyek ini adalah sistem pengenalan wajah sederhana namun efektif yang bekerja secara *real-time* menggunakan kamera (webcam). Sistem ini membandingkan wajah yang tertangkap kamera dengan database gambar lokal di folder `wajah_dikenal` dan menampilkan nama orang tersebut di layar.

## 🚀 Fitur Utama
- **Deteksi Wajah Real-time**: Mengenali wajah secara langsung melalui webcam.
- **Akurasi Tinggi**: Menggunakan pustaka `face_recognition` yang berbasis pada model *Deep Learning* dlib.
- **Optimasi Performa**: Proses komputasi dilakukan pada skala gambar 1/4 untuk menjaga FPS tetap stabil.
- **Mudah Dikonfigurasi**: Cukup masukkan foto ke dalam folder tertentu untuk menambah database wajah.

## 🛠️ Teknologi yang Digunakan
- **Python**: Bahasa pemrograman utama.
- **OpenCV**: Untuk pemrosesan gambar dan akses kamera.
- **Dlib**: Engine utama untuk deteksi dan pengenalan fitur wajah.
- **Face Recognition**: Wrapper library untuk memudahkan penggunaan model dlib.
- **NumPy**: Untuk manipulasi array dan perhitungan jarak wajah.

## 📋 Prasyarat
Sebelum menginstal, pastikan Anda telah menginstal:
1. **Python 3.x**
2. **C++ Compiler** (Diperlukan oleh `dlib`). Untuk Windows, instal **Visual Studio Community** dengan beban kerja "Desktop development with C++".
3. **CMake**: Diperlukan untuk proses kompilasi `dlib`.

## ⚙️ Instalasi

1. **Clone repositori ini atau download file proyeknya.**

2. **Buat Virtual Environment (Opsional tapi disarankan):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Untuk Linux/Mac
   # atau
   venv\Scripts\activate     # Untuk Windows
   ```

3. **Instal dependensi yang diperlukan:**
   ```bash
   pip install -r requirement.txt
   ```
   *Catatan: Instalasi `dlib` mungkin memakan waktu beberapa menit karena proses kompilasi.*

## 📸 Cara Penggunaan

1. **Siapkan Gambar Wajah:**
   - Masukkan foto orang yang ingin dikenali ke dalam folder `wajah_dikenal/`.
   - Nama file foto tersebut akan digunakan sebagai nama orang yang muncul di layar (contoh: `Budi Santoso.jpg` akan muncul sebagai "BUDI SANTOSO").
   - Pastikan foto hanya berisi satu wajah yang jelas.

2. **Jalankan Program:**
   ```bash
   python main.py
   ```

3. **Interaksi:**
   - Arahkan kamera ke wajah Anda.
   - Jika wajah dikenali, kotak hijau dan nama akan muncul.
   - Tekan tombol **'q'** pada keyboard untuk keluar dari program.

## 📁 Struktur Proyek
```text
face-recognized/
├── venv/                # Virtual environment (jika dibuat)
├── wajah_dikenal/       # Database gambar (Masukkan foto di sini)
├── main.py              # Script utama program
├── requirement.txt      # Daftar pustaka yang dibutuhkan
└── readme.md            # Dokumentasi proyek
```

## 📝 Catatan Penting
- Jika program berjalan lambat, pastikan pencahayaan cukup baik.
- Kualitas pengenalan sangat bergantung pada kualitas foto referensi di folder `wajah_dikenal`.
- Untuk performa maksimal di Windows, disarankan menjalankan script menggunakan terminal yang mendukung akselerasi perangkat keras.
