# Dataset - NIH Chest X-ray (Random Sample)

This project uses a **random sample** of the NIH Chest X-ray Dataset
(ChestX-ray14) for training the MobileNetV2 screening model.

## 1. Download the dataset

The full dataset is hosted on:
- NIH Clinical Center: https://nihcc.app.box.com/v/ChestXray-NIHCC
- Kaggle mirror: https://www.kaggle.com/datasets/nih-chest-xrays/data

Download:
1. `Data_Entry_2017.csv` (metadata with `Image Index` and `Finding Labels` columns)
2. A subset of the image archives (e.g. `images_001.tar.gz` ... `images_012.tar.gz`)

## 2. Expected folder layout (before running `dataset_prep.py`)

```
dataset/
├── Data_Entry_2017.csv     <- NIH metadata CSV
├── images_raw/              <- extracted NIH images (any subset)
│   ├── 00000001_000.png
│   ├── 00000001_001.png
│   └── ...
```

## 3. Generate the random sample

From the `model/` directory:

```bash
python dataset_prep.py --samples-per-class 200
```

This will:
- Randomly sample up to 200 "Normal" and 200 "Possible Abnormality" images
- Copy them into `dataset/images/`
- Write `dataset/labels.csv` with columns: `filename, label, label_name`

## 4. Resulting layout (after `dataset_prep.py`)

```
dataset/
├── Data_Entry_2017.csv
├── images_raw/
├── images/                   <- sampled images used for training
│   ├── 00000013_005.png
│   └── ...
└── labels.csv                <- filename, label (0/1), label_name
```

`dataset/images/` and `labels.csv` are git-ignored by default (see root
`.gitignore`) since image datasets should not be committed to source
control. Each team member should run `dataset_prep.py` locally (or
download a shared sample) before training.
