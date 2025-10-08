import cv2
import os

# Fungsi resize 1:1 dengan padding hitam
def resize_to_square(image, target_size=416):
    h, w = image.shape[:2]
    if h == w:
        return cv2.resize(image, (target_size, target_size))

    if h > w:
        pad = (h - w) // 2
        image = cv2.copyMakeBorder(image, 0, 0, pad, pad, cv2.BORDER_CONSTANT, value=[0, 0, 0])
    else:
        pad = (w - h) // 2
        image = cv2.copyMakeBorder(image, pad, pad, 0, 0, cv2.BORDER_CONSTANT, value=[0, 0, 0])

    return cv2.resize(image, (target_size, target_size))


# Path penyimpanan (ubah ke folder sesuai huruf)
save_dir = r"E:\hijaiyah_od\dataset\data\Ya"
os.makedirs(save_dir, exist_ok=True)

# Dapatkan prefix nama huruf dari nama folder terakhir
prefix = os.path.basename(save_dir)

# Hitung jumlah file yang sudah ada untuk menentukan nomor awal
existing_files = [f for f in os.listdir(save_dir) if f.startswith(prefix) and f.endswith(".jpg")]
counter = len(existing_files) + 1

# Mulai webcam
cap = cv2.VideoCapture(0)

print(f"[INFO] Menyimpan sebagai: {prefix}XXX.jpg")
print("[INFO] Tekan 's' untuk menyimpan gambar, 'ESC' untuk keluar...")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Gagal membaca dari webcam.")
        break

    frame = cv2.flip(frame, 1)  # agar tidak mirror

    square_frame = resize_to_square(frame)

    cv2.imshow("1:1 View (Tekan 's' untuk simpan)", square_frame)

    key = cv2.waitKey(1)
    if key == ord('s'):
        filename = f"{prefix}{counter:03}.jpg"
        filepath = os.path.join(save_dir, filename)
        cv2.imwrite(filepath, square_frame)
        print(f"[✔] Gambar disimpan: {filepath}")
        counter += 1
    elif key == 27:
        break

cap.release()
cv2.destroyAllWindows()