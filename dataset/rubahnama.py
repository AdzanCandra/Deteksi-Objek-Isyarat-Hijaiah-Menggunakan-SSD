import os
import xml.etree.ElementTree as ET

# Folder asal
folder_path = r"E:\hijaiyah_od\dataset\Ya"
# Folder tujuan
output_path = r"E:\hijaiyah_od\dataset\latih"
# Nama kelas (huruf)
label = "Ya"

# Buat folder tujuan kalau belum ada
os.makedirs(output_path, exist_ok=True)

# Ambil dan sortir semua file XML berdasarkan nomor, ascending
files = [f for f in os.listdir(folder_path) if f.endswith(".xml")]
files.sort(key=lambda x: int(''.join(filter(str.isdigit, x))))

# Total file
total = len(files)

# Proses file secara reverse
for i, xml_file in enumerate(reversed(files), start=1):
    new_number = f"{i:03}"  # 001, 002, ...
    new_name = f"{label}{new_number}"
    
    # File lama
    old_xml_path = os.path.join(folder_path, xml_file)
    old_img_path = old_xml_path.replace(".xml", ".jpg")

    # File baru
    new_xml_path = os.path.join(output_path, new_name + ".xml")
    new_img_path = os.path.join(output_path, new_name + ".jpg")

    # Salin dan ubah XML
    tree = ET.parse(old_xml_path)
    root = tree.getroot()

    # Ganti filename
    filename_node = root.find('filename')
    if filename_node is not None:
        filename_node.text = new_name + ".jpg"

    # Ganti path
    path_node = root.find('path')
    if path_node is not None:
        path_node.text = os.path.join(output_path, new_name + ".jpg")

    # Ganti folder jika perlu
    folder_node = root.find('folder')
    if folder_node is not None:
        folder_node.text = label

    # Simpan XML baru
    tree.write(new_xml_path)

    # Salin dan rename gambar
    if os.path.exists(old_img_path):
        os.rename(old_img_path, new_img_path)

    # Hapus XML lama
    os.remove(old_xml_path)

print("✅ Semua file berhasil di-reverse, rename, dan dipindahkan ke folder latih.")