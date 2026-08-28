"""
prepare_dataset.py
-------------------
Splits a raw leaf-image dataset into train/val/test folders.

Expected input structure (place your downloaded dataset here):

    data/raw/
        Tomato___Early_blight/
            img1.jpg
            img2.jpg
            ...
        Tomato___Late_blight/
            img1.jpg
            ...
        Tomato___healthy/
            img1.jpg
            ...
        ... (one folder per class)

This matches the folder layout of the popular PlantVillage dataset
(available on Kaggle: "PlantVillage Dataset").

Output structure (created automatically):

    data/processed/
        train/<class_name>/...
        val/<class_name>/...
        test/<class_name>/...

Usage:
    python utils/prepare_dataset.py
"""

import os
import random
import shutil
import sys

# allow running this file directly (python utils/prepare_dataset.py)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config import (
    RAW_DATA_DIR,
    TRAIN_DIR,
    VAL_DIR,
    TEST_DIR,
    TRAIN_SPLIT,
    VAL_SPLIT,
    TEST_SPLIT,
    SEED,
    VALID_EXTENSIONS,
)


def get_class_folders(raw_dir):
    """Return list of class subfolder names inside raw_dir."""
    if not os.path.isdir(raw_dir):
        raise FileNotFoundError(
            f"Raw data folder not found: {raw_dir}\n"
            f"Please download a leaf-disease dataset (e.g. PlantVillage from Kaggle) "
            f"and place its class folders inside: {raw_dir}"
        )
    classes = [
        d for d in sorted(os.listdir(raw_dir))
        if os.path.isdir(os.path.join(raw_dir, d))
    ]
    if not classes:
        raise ValueError(
            f"No class folders found inside {raw_dir}. "
            f"Expected one subfolder per disease class."
        )
    return classes


def list_images(folder):
    """Return list of valid image filenames in a folder."""
    return [
        f for f in os.listdir(folder)
        if f.lower().endswith(VALID_EXTENSIONS)
    ]


def split_list(items, train_ratio, val_ratio, test_ratio, seed):
    assert abs(train_ratio + val_ratio + test_ratio - 1.0) < 1e-6, \
        "Split ratios must sum to 1.0"
    items = items[:]
    random.Random(seed).shuffle(items)
    n = len(items)
    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)
    train_items = items[:n_train]
    val_items = items[n_train:n_train + n_val]
    test_items = items[n_train + n_val:]
    return train_items, val_items, test_items


def copy_files(files, src_folder, dst_folder):
    os.makedirs(dst_folder, exist_ok=True)
    for fname in files:
        shutil.copy2(
            os.path.join(src_folder, fname),
            os.path.join(dst_folder, fname),
        )


def prepare_dataset():
    print(f"Scanning raw dataset at: {RAW_DATA_DIR}")
    classes = get_class_folders(RAW_DATA_DIR)
    print(f"Found {len(classes)} classes: {classes}\n")

    summary = {}

    for class_name in classes:
        class_folder = os.path.join(RAW_DATA_DIR, class_name)
        images = list_images(class_folder)

        if not images:
            print(f"  [!] Skipping '{class_name}': no valid images found")
            continue

        train_imgs, val_imgs, test_imgs = split_list(
            images, TRAIN_SPLIT, VAL_SPLIT, TEST_SPLIT, SEED
        )

        copy_files(train_imgs, class_folder, os.path.join(TRAIN_DIR, class_name))
        copy_files(val_imgs, class_folder, os.path.join(VAL_DIR, class_name))
        copy_files(test_imgs, class_folder, os.path.join(TEST_DIR, class_name))

        summary[class_name] = {
            "total": len(images),
            "train": len(train_imgs),
            "val": len(val_imgs),
            "test": len(test_imgs),
        }

        print(
            f"  {class_name}: total={len(images)} "
            f"-> train={len(train_imgs)}, val={len(val_imgs)}, test={len(test_imgs)}"
        )

    print("\nDataset split complete.")
    print(f"  Train dir: {TRAIN_DIR}")
    print(f"  Val dir:   {VAL_DIR}")
    print(f"  Test dir:  {TEST_DIR}")

    return summary


if __name__ == "__main__":
    prepare_dataset()
