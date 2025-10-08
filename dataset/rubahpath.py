import os
import xml.etree.ElementTree as ET

# Folder tempat file XML berada
folder_path = r"E:\hijaiyah_od\dataset\valid"

# Path tujuan yang baru
new_base_path = r"E:\hijaiyah_od\dataset\valid"

# Loop semua file XML
for filename in os.listdir(folder_path):
    if not filename.endswith(".xml"):
        continue

    xml_path = os.path.join(folder_path, filename)

    tree = ET.parse(xml_path)
    root = tree.getroot()

    # Ambil nama file gambar dari elemen <filename>
    filename_node = root.find("filename")
    if filename_node is not None:
        current_filename = filename_node.text  # contoh: Ain097.jpg

        # Ganti path menjadi valid + nama file
        path_node = root.find("path")
        if path_node is not None:
            path_node.text = os.path.join(new_base_path, current_filename)

        # Ganti isi <folder> jadi 'valid'
        folder_node = root.find("folder")
        if folder_node is not None:
            folder_node.text = "valid"

        # Simpan XML setelah diubah
        tree.write(xml_path)

print("✅ Semua <path> dan <folder> di file XML berhasil diubah ke 'valid'.")
