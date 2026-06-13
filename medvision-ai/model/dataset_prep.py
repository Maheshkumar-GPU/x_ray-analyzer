"""
Dataset Preparation Script
-----------------------------
Prepares a random sample of the NIH Chest X-ray dataset for training the
MedVision AI MobileNetV2 classifier.

Expected input (downloaded manually - see dataset/README.md):
  dataset/
    images_raw/                  <- folder containing the full NIH image set
    Data_Entry_2017.csv          <- NIH metadata CSV (Image Index, Finding Labels, ...)

This script will:
  1. Read the NIH metadata CSV.
  2. Map each image's "Finding Labels" to a binary label:
       "No Finding" -> Normal (0)
       anything else -> Possible Abnormality (1)
  3. Randomly sample N images per class (balanced where possible).
  4. Copy the sampled images into dataset/images/.
  5. Write dataset/labels.csv with columns: filename, label (0/1), label_name.

Usage:
    python dataset_prep.py --samples-per-class 200
"""

import argparse
import csv
import random
import shutil
from pathlib import Path

from model_config import DATASET_DIR, IMAGES_DIR, LABELS_CSV, NORMAL_LABEL, CLASS_NAMES

RAW_IMAGES_DIR = DATASET_DIR / "images_raw"
NIH_METADATA_CSV = DATASET_DIR / "Data_Entry_2017.csv"


def build_label_index() -> list:
    """Read NIH metadata CSV and return a list of (filename, binary_label) tuples."""
    if not NIH_METADATA_CSV.exists():
        raise FileNotFoundError(
            f"NIH metadata CSV not found at {NIH_METADATA_CSV}. "
            "See dataset/README.md for download instructions."
        )

    entries = []
    with open(NIH_METADATA_CSV, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            filename = row["Image Index"]
            findings = row["Finding Labels"]
            label = 0 if findings.strip() == NORMAL_LABEL else 1
            entries.append((filename, label))
    return entries


def sample_and_copy(entries: list, samples_per_class: int, seed: int = 42):
    """Randomly sample images per class, copy them to dataset/images/, and write labels.csv."""
    random.seed(seed)

    by_class = {0: [], 1: []}
    for filename, label in entries:
        by_class[label].append(filename)

    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    selected = []
    for label, filenames in by_class.items():
        random.shuffle(filenames)
        chosen = filenames[:samples_per_class]
        selected.extend((f, label) for f in chosen)

    copied = 0
    skipped = 0
    rows = []

    for filename, label in selected:
        src = RAW_IMAGES_DIR / filename
        if not src.exists():
            skipped += 1
            continue

        dst = IMAGES_DIR / filename
        shutil.copy2(src, dst)
        rows.append([filename, label, CLASS_NAMES[label]])
        copied += 1

    with open(LABELS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["filename", "label", "label_name"])
        writer.writerows(rows)

    print(f"Copied {copied} images, skipped {skipped} (not found in {RAW_IMAGES_DIR}).")
    print(f"Labels written to {LABELS_CSV}")


def main():
    parser = argparse.ArgumentParser(description="Prepare a random sample of NIH Chest X-ray dataset.")
    parser.add_argument(
        "--samples-per-class",
        type=int,
        default=200,
        help="Number of images to sample per class (Normal / Possible Abnormality).",
    )
    args = parser.parse_args()

    print("Reading NIH metadata CSV...")
    entries = build_label_index()
    print(f"Found {len(entries)} labeled images in metadata.")

    sample_and_copy(entries, args.samples_per_class)


if __name__ == "__main__":
    main()
