import cv2
import face_recognition
import os
import numpy as np

# 1. Mendefinisikan path ke folder berisi gambar wajah yang sudah kita siapkan
path = 'wajah_dikenal'
images = []      # List untuk menyimpan matriks gambar
classNames = []  # List untuk menyimpan nama orang (dari nama file)
myList = os.listdir(path)

print("Memuat gambar wajah yang dikenal...")

# 2. Membaca setiap gambar di folder dan mengambil namanya
for cl in myList:
    # Membaca gambar menggunakan OpenCV
    curImg = cv2.imread(f'{path}/{cl}')
    images.append(curImg)
    # Mengambil nama file tanpa ekstensi (misal: 'Budi.jpg' menjadi 'Budi')
    classNames.append(os.path.splitext(cl)[0])

print(f"Wajah yang dimuat: {classNames}")

# 3. Fungsi untuk mengekstrak "Encoding" (fitur unik/DNA wajah) dari setiap gambar
def findEncodings(images):
    encodeList = []
    for img in images:
        # OpenCV menggunakan format BGR, sedangkan face_recognition menggunakan RGB
        # Jadi kita harus mengubah format warnanya terlebih dahulu
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Mengekstrak encoding wajah (mengambil indeks ke-0 karena diasumsikan hanya ada 1 wajah per foto)
        encodings = face_recognition.face_encodings(img)
        if len(encodings) > 0:
            encodeList.append(encodings[0])
        else:
            print("Wajah tidak ditemukan pada salah satu gambar!")
    return encodeList

# Menyimpan encoding dari wajah yang sudah dikenal ke dalam variabel
encodeListKnown = findEncodings(images)
print('Encoding Wajah Selesai!')

# 4. Membuka Kamera (Angka 0 biasanya untuk webcam bawaan laptop)
cap = cv2.VideoCapture(0)

print("Membuka kamera. Tekan 'q' pada keyboard untuk keluar.")

while True:
    # Membaca frame dari kamera secara terus menerus (video)
    success, img = cap.read()
    
    # Memperkecil ukuran gambar frame menjadi 1/4 agar proses komputasi lebih cepat
    imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)
    
    # Menemukan semua lokasi wajah pada frame kamera saat ini
    facesCurFrame = face_recognition.face_locations(imgS)
    # Mengekstrak encoding untuk semua wajah yang ditemukan pada frame kamera saat ini
    encodesCurFrame = face_recognition.face_encodings(imgS, facesCurFrame)
    
    # 5. Mencocokkan wajah di kamera dengan wajah yang kita kenal
    for encodeFace, faceLoc in zip(encodesCurFrame, facesCurFrame):
        # Membandingkan encoding
        matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
        # Menghitung jarak kemiripan (semakin kecil nilainya, semakin mirip)
        faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)
        
        # Mencari indeks dengan jarak terkecil (paling mirip)
        matchIndex = np.argmin(faceDis)
        
        # Jika cocok (True), ambil namanya
        if matches[matchIndex]:
            name = classNames[matchIndex].upper()
            
            # Mengembalikan koordinat wajah ke ukuran asli (dikali 4 karena tadi diperkecil 1/4)
            y1, x2, y2, x1 = faceLoc
            y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
            
            # 6. Menggambar kotak wajah dan menampilkan nama
            # Menggambar kotak di sekitar wajah (Warna Hijau)
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            # Menggambar kotak berlatar bawah untuk teks nama
            cv2.rectangle(img, (x1, y2 - 35), (x2, y2), (0, 255, 0), cv2.FILLED)
            # Menulis teks nama
            cv2.putText(img, name, (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)

            print("COCOK MEK")

    # Menampilkan hasil akhir ke layar monitor
    cv2.imshow('Webcam - Face Recognition', img)
    
    # Program berhenti jika tombol 'q' ditekan
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Membersihkan dan menutup kamera
cap.release()
cv2.destroyAllWindows()