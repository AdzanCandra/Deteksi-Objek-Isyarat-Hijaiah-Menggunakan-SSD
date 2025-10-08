import tensorflow as tf
import numpy as np
import cv2
from PIL import Image
from object_detection.utils import visualization_utils as vis_util
from object_detection.utils import label_map_util

# Load model
model = tf.saved_model.load('models/saved_model')


# Load model
detect_fn = tf.saved_model.load("models/saved_model")

# Load label map
category_index = label_map_util.create_category_index_from_labelmap("models/label_map.pbtxt", use_display_name=True)

def detect_object(image_path, output_path):
    image_np = cv2.imread(image_path)
    image_np = cv2.cvtColor(image_np, cv2.COLOR_BGR2RGB)  # Konversi BGR ke RGB (opsional)
    image_np = np.expand_dims(image_np, axis=0).astype(np.uint8)  # Tambah batch dimension
    #print("Original shape:", image_np.shape)

    # Jika berbentuk (1, 1, 416, 3), hilangkan dimensi yang tidak diperlukan
    if image_np.ndim == 5:  # (1, 1, height, width, 3)
        image_np = np.squeeze(image_np, axis=(0, 1))
    elif image_np.ndim == 4:  # (1, height, width, 3)
        image_np = np.squeeze(image_np, axis=0)
    elif image_np.ndim == 3:  # (height, width, 3) -> sudah benar
        pass
    else:
        raise ValueError(f"Unexpected input shape: {image_np.shape}")

    #print("Fixed shape:", image_np.shape)
    # Tambahkan dimensi batch
    image_np_expanded = np.expand_dims(image_np, axis=0)

    # Konversi ke tensor
    input_tensor = tf.convert_to_tensor(image_np_expanded, dtype=tf.uint8)

    # Jalankan inferensi
    
    detections = detect_fn(input_tensor)

    # Visualisasi hasil
    vis_util.visualize_boxes_and_labels_on_image_array(
        image_np,
        np.array(detections['detection_boxes'][0]),
        np.array(detections['detection_classes'][0], dtype=int),
        np.array(detections['detection_scores'][0]),
        category_index,
        use_normalized_coordinates=True,
        line_thickness=3
    )
    
    # Simpan hasil
    cv2.imwrite(output_path, cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR))
    return output_path

    #cv2.imshow("Hijaiyah Detection", cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR))
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()


