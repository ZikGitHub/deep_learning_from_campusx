import os
import shutil
import random

# Paths
source_dir = 'PetImages'
train_dir = 'train'
test_dir = 'test'

# Categories
categories = ['Cat', 'Dog']

# Split ratio
train_ratio = 0.8

for category in categories:
    # Source category folder
    src_cat_dir = os.path.join(source_dir, category)
    
    # Get list of all images
    images = [f for f in os.listdir(src_cat_dir) if f.endswith('.jpg')]
    
    # Shuffle the images
    random.shuffle(images)
    
    # Split into train and test
    split_idx = int(len(images) * train_ratio)
    train_images = images[:split_idx]
    test_images = images[split_idx:]
    
    # Copy to train
    for img in train_images:
        src_path = os.path.join(src_cat_dir, img)
        dst_path = os.path.join(train_dir, category, img)
        shutil.copy(src_path, dst_path)
    
    # Copy to test
    for img in test_images:
        src_path = os.path.join(src_cat_dir, img)
        dst_path = os.path.join(test_dir, category, img)
        shutil.copy(src_path, dst_path)
    
    print(f'{category}: {len(train_images)} train, {len(test_images)} test')