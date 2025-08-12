import os
import shutil
import random

# --- IMPORTANT: PATH CONFIGURATION ---
# The base_dir is set to '.' which means the script will look for
# 'images' and 'annotations' folders in the same directory it's being run from.
# Ensure this 'split_dataset.py' file is directly inside your main 'dataset' folder,
# alongside the 'images' and 'annotations' folders.
base_dir = '.' # This means 'the current directory where the script is running'

images_dir = os.path.join(base_dir, 'dataset')
annotations_dir = os.path.join(base_dir, 'annotations')

# Create destination directories for train, validation, and test sets
# These will be created directly inside your base_dir (your 'dataset' folder)
train_img_dir = os.path.join(base_dir, 'train', 'images')
train_ann_dir = os.path.join(base_dir, 'train', 'annotations')
val_img_dir = os.path.join(base_dir, 'validation', 'images')
val_ann_dir = os.path.join(base_dir, 'validation', 'annotations')
test_img_dir = os.path.join(base_dir, 'test', 'images')
test_ann_dir = os.path.join(base_dir, 'test', 'annotations')

# Create directories if they don't exist
os.makedirs(train_img_dir, exist_ok=True)
os.makedirs(train_ann_dir, exist_ok=True)
os.makedirs(val_img_dir, exist_ok=True)
os.makedirs(val_ann_dir, exist_ok=True)
os.makedirs(test_img_dir, exist_ok=True)
os.makedirs(test_ann_dir, exist_ok=True)

# Get list of all image files (assuming corresponding XML files exist)
# We will split based on image names to ensure paired image-annotation files
image_files = [f for f in os.listdir(images_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
random.shuffle(image_files) # Shuffle the list for randomness

# Define split percentages
train_split = 0.7   # 70% for training
val_split = 0.15    # 15% for validation
# Remaining will automatically be for testing (100% - 70% - 15% = 15%)

num_images = len(image_files)
num_train = int(num_images * train_split)
num_val = int(num_images * val_split)
num_test = num_images - num_train - num_val # Calculate test count based on remaining

print(f"Total images: {num_images}")
print(f"Train images: {num_train}")
print(f"Validation images: {num_val}")
print(f"Test images: {num_test}")

# Divide the files into train, validation, and test lists
train_files = image_files[:num_train]
val_files = image_files[num_train : num_train + num_val]
test_files = image_files[num_train + num_val :]

# Function to move files (image and its corresponding annotation)
def move_files(file_list, dest_img_dir, dest_ann_dir):
    for filename in file_list:
        # Move image
        original_image_path = os.path.join(images_dir, filename)
        if os.path.exists(original_image_path):
            shutil.copy(original_image_path, os.path.join(dest_img_dir, filename))
        else:
            print(f"Warning: Image file {filename} not found at {original_image_path}. Skipping.")
            continue # Skip to next file if image not found
        
        # Move annotation (assuming same base name, different extension)
        base_name = os.path.splitext(filename)[0] # Gets 'image_001' from 'image_001.jpg'
        annotation_filename = base_name + '.xml'  # Reconstructs 'image_001.xml'
        
        original_annotation_path = os.path.join(annotations_dir, annotation_filename)
        
        if os.path.exists(original_annotation_path):
            shutil.copy(original_annotation_path, os.path.join(dest_ann_dir, annotation_filename))
        else:
            print(f"Warning: Annotation file for {filename} not found at {original_annotation_path}. Skipping.")

print("\nMoving training files...")
move_files(train_files, train_img_dir, train_ann_dir)
print("Moving validation files...")
move_files(val_files, val_img_dir, val_ann_dir)
print("Moving test files...")
move_files(test_files, test_img_dir, test_ann_dir)

print("\nDataset splitting complete! Check your 'dataset' folder.")