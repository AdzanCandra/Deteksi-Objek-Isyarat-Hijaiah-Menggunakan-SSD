import cv2
import numpy as np
import tensorflow as tf
import os
from object_detection.utils import label_map_util
from object_detection.utils import visualization_utils as viz_utils
from datetime import datetime

# === Konfigurasi path ===
MODEL_DIR = 'e:/hijaiyah_od/models/saved/saved_model'
LABELMAP_PATH = 'e:/hijaiyah_od/models/label_map.pbtxt'
SAVE_DIR = 'e:/hijaiyah_od/static/results'

# Buat folder hasil jika belum ada
os.makedirs(SAVE_DIR, exist_ok=True)

# Load model dan label
print("[INFO] Loading model...")
detect_fn = tf.saved_model.load(MODEL_DIR)
category_index = label_map_util.create_category_index_from_labelmap(LABELMAP_PATH, use_display_name=True)
print("[INFO] Model loaded.")

# Mulai kamera
cap = cv2.VideoCapture(0)
print("[INFO] Tekan [SPASI] untuk mengambil gambar. Tekan [X] untuk keluar.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Kamera tidak tersedia.")
        break

    frame = cv2.flip(frame, 1)  # Flip horizontal supaya gak mirror

    # Tampilkan frame
    cv2.imshow("Tekan [SPASI] untuk Ambil Gambar", frame)
    key = cv2.waitKey(1) & 0xFF

    # Tekan tombol spasi untuk ambil foto
    if key == ord(' '):
        # Proses deteksi
        input_tensor = tf.convert_to_tensor(np.expand_dims(frame, 0), dtype=tf.uint8)
        detections = detect_fn(input_tensor)

        num_detections = int(detections.pop('num_detections'))
        detections = {key: value[0, :num_detections].numpy() for key, value in detections.items()}
        detections['num_detections'] = num_detections
        detections['detection_classes'] = detections['detection_classes'].astype(np.int64)

        # Salin frame dan tambahkan bounding box
        image_with_detections = frame.copy()
        viz_utils.visualize_boxes_and_labels_on_image_array(
            image_with_detections,
            detections['detection_boxes'],
            detections['detection_classes'],
            detections['detection_scores'],
            category_index,
            use_normalized_coordinates=True,
            max_boxes_to_draw=1,
            min_score_thresh=0.5
        )

        # Simpan hasil deteksi
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_path = os.path.join(SAVE_DIR, f"deteksi_{timestamp}.jpg")
        cv2.imwrite(save_path, image_with_detections)
        print(f"[✔] Gambar disimpan: {save_path}")

    # Tekan X untuk keluar
    elif key == ord('x') or key == ord('X'):
        print("[INFO] Program dihentikan.")
        break

# Bersihkan
cap.release()
cv2.destroyAllWindows()