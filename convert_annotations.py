import os
import xml.etree.ElementTree as ET
import shutil # Added for deleting labels folders if needed

# --- CONFIGURATION ---
# !! IMPORTANT: Set this to the root of your main dataset folder (C:\signsclassification) !!
base_dataset_path = 'C:/signsclassification'

# Your final class names in the EXACT order you want their numerical IDs to be
# 'normal' will be 0, 'damaged' will be 1
CLASSES = ['normal', 'damaged']

# --- CLASS NAME MAPPING ---
# This dictionary maps any inconsistent names found in your XMLs to your desired final class names.
# Adjust these mappings based on what you might have actually typed in LabelImg.
CLASS_NAME_MAP = {
    'undamaged': 'normal',  # Example: if you typed 'undamaged' instead of 'normal'
    'good': 'normal',       # Example: if you typed 'good' instead of 'normal'
    'broken': 'damaged',    # Example: if you typed 'broken' instead of 'damaged'
    'faded': 'damaged',     # Example: if you typed 'faded' instead of 'damaged'
    'moistured': 'damaged', # Example: if you typed 'moistured' instead of 'damaged'
    'bent': 'damaged',      # Example: if you typed 'bent' instead of 'damaged'
    'damage': 'damaged',    # Example: if you typed 'damage' instead of 'damaged'
    'damged': 'damaged'     # Example: a common typo
}


# Input and output directories (these paths are relative to base_dataset_path)
xml_input_dirs = [
    os.path.join(base_dataset_path, 'train', 'annotations'),
    os.path.join(base_dataset_path, 'validation', 'annotations'),
    os.path.join(base_dataset_path, 'test', 'annotations')
]
yolo_output_dirs = [
    os.path.join(base_dataset_path, 'train', 'labels'),
    os.path.join(base_dataset_path, 'validation', 'labels'),
    os.path.join(base_dataset_path, 'test', 'labels')
]

# --- Function to delete old 'labels' folders before conversion ---
def delete_old_labels_folders():
    for output_dir in yolo_output_dirs:
        if os.path.exists(output_dir):
            try:
                shutil.rmtree(output_dir)
                print(f"Deleted old labels folder: {output_dir}")
            except OSError as e:
                print(f"Error deleting folder {output_dir}: {e}")

# --- Conversion Logic ---
def convert_xml_to_yolo(xml_filepath, output_dir):
    tree = ET.parse(xml_filepath)
    root = tree.getroot()

    img_width = int(root.find('size').find('width').text)
    img_height = int(root.find('size').find('height').text)

    yolo_lines = []
    for obj in root.findall('object'):
        original_class_name = obj.find('name').text

        # Apply mapping: if original_class_name is in MAP, use its mapped value, else use original
        mapped_class_name = CLASS_NAME_MAP.get(original_class_name, original_class_name)

        if mapped_class_name not in CLASSES:
            # This is a critical error if it happens. Means a label in XML is neither in CLASSES nor in MAP.
            print(f"ERROR: Final mapped class '{mapped_class_name}' from original '{original_class_name}' not found in CLASSES list. Skipping object in {xml_filepath}")
            continue

        class_id = CLASSES.index(mapped_class_name)

        bndbox = obj.find('bndbox')
        xmin = int(bndbox.find('xmin').text)
        ymin = int(bndbox.find('ymin').text)
        xmax = int(bndbox.find('xmax').text)
        ymax = int(bndbox.find('ymax').text)

        # Convert to YOLO format (normalized center_x, center_y, width, height)
        x_center = (xmin + xmax) / (2.0 * img_width)
        y_center = (ymin + ymax) / (2.0 * img_height)
        box_width = (xmax - xmin) / img_width
        box_height = (ymax - ymin) / img_height

        yolo_lines.append(f"{class_id} {x_center:.6f} {y_center:.6f} {box_width:.6f} {box_height:.6f}")

    # Save the YOLO .txt file
    output_filename = os.path.splitext(os.path.basename(xml_filepath))[0] + '.txt'
    output_filepath = os.path.join(output_dir, output_filename)
    
    with open(output_filepath, 'w') as f:
        for line in yolo_lines:
            f.write(line + '\n')

# --- MAIN CONVERSION PROCESS ---
print("Deleting old 'labels' folders...")
delete_old_labels_folders() # Call the function to clean up

for i, xml_dir in enumerate(xml_input_dirs):
    output_dir = yolo_output_dirs[i]
    os.makedirs(output_dir, exist_ok=True) # Create 'labels' directory

    print(f"Converting XMLs in '{xml_dir}' to YOLO TXT in '{output_dir}'...")
    xml_files = [f for f in os.listdir(xml_dir) if f.lower().endswith('.xml')]
    
    if not xml_files:
        print(f"No XML files found in {xml_dir}. Skipping.")
        continue

    for xml_file in xml_files:
        xml_filepath = os.path.join(xml_dir, xml_file)
        convert_xml_to_yolo(xml_filepath, output_dir)
    print(f"Finished converting XMLs for {os.path.basename(os.path.dirname(xml_dir))}.")

print("\nAnnotation conversion complete! Check your 'labels' folders.")