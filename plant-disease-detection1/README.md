# Smart Plant Disease Detection for Sustainable Farming

Image-based leaf disease classifier (transfer learning CNN) + Streamlit web app.
Upload a leaf photo → get the predicted disease + a sustainable treatment tip.

This project is being built **step by step** (due to usage limits). Each step
adds a working chunk of code on top of the previous one.

## Progress

- [x] Step 1 — Project setup + dataset handling script
- [x] Step 2 — Model training code (transfer learning CNN)
- [x] Step 3 — Streamlit app (image upload + prediction UI)
- [x] Step 4 — Expanded disease info + sustainable treatment suggestions module
- [x] **Step 5 — Final polish + documentation/report content** (this delivery)

**Project is now complete end-to-end** 🎉

## Folder structure

```
plant-disease-detection/
├── data/
│   ├── raw/            <- put your downloaded dataset here (one folder per class)
│   └── processed/      <- auto-generated train/val/test split goes here
├── model/
│   ├── model_builder.py       <- MobileNetV2 transfer learning architecture
│   ├── train.py                 <- trains the model (2 phases), saves it
│   ├── evaluate.py               <- test-set evaluation + classification report
│   └── predict_single_image.py    <- CLI: test one image without the web app
├── app/
│   ├── streamlit_app.py    <- the web app
│   └── disease_info.py       <- disease name -> description + sustainable treatment tip
├── utils/
│   ├── config.py         <- all paths/settings in one place
│   └── prepare_dataset.py <- splits raw dataset into train/val/test
├── docs/
│   └── PROJECT_DOCUMENTATION.md  <- thesis-ready write-up (problem statement,
│                                     methodology, architecture, results template)
├── requirements.txt
├── .gitignore
└── README.md
```

## Step 1 setup instructions

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get a dataset.** Recommended: the free **PlantVillage dataset** on Kaggle
   (search "PlantVillage Dataset"). It contains labeled leaf images for
   several crops (tomato, potato, corn, apple, etc.) with healthy and
   diseased classes.

3. **Place the dataset** so it looks like this:
   ```
   data/raw/
       Tomato___Early_blight/
           image1.jpg
           image2.jpg
       Tomato___Late_blight/
           ...
       Tomato___healthy/
           ...
   ```
   (One subfolder per class — this is exactly how PlantVillage is organized.)

4. **Run the split script:**
   ```bash
   python utils/prepare_dataset.py
   ```
   This creates `data/processed/train`, `data/processed/val`, and
   `data/processed/test` folders automatically (70% / 15% / 15% split by
   default — configurable in `utils/config.py`).

## Step 2: training the model

New files added:

```
model/
├── model_builder.py   <- builds MobileNetV2-based transfer learning model
├── train.py            <- trains the model (2 phases) and saves it
└── evaluate.py          <- evaluates trained model on the test set
```

**How training works:**
1. **Phase 1** — MobileNetV2 base is frozen (pretrained ImageNet weights kept
   as-is), only the new classification head is trained. Fast and stable.
2. **Phase 2 (fine-tuning)** — top layers of MobileNetV2 are unfrozen and
   trained with a much lower learning rate to squeeze out extra accuracy.

Data augmentation (rotation, zoom, flips, shifts) is applied to the training
set only, to help the model generalize and reduce overfitting — useful since
real farm photos won't look as clean as lab dataset images.

**To train (once your dataset is split via Step 1):**
```bash
python model/train.py
```
This will:
- Load `data/processed/train` and `data/processed/val`
- Train the model in two phases
- Save the best model to `model/plant_disease_model.h5`
- Save the class name mapping to `model/class_indices.json`
- Save training history to `model/training_history.json`

**To evaluate on the test set after training:**
```bash
python model/evaluate.py
```
This prints test accuracy/loss plus a per-class precision/recall/F1 report —
useful content for your thesis results section.

> Note: training needs a GPU-enabled environment to run in reasonable time
> (Google Colab's free GPU works well for this). On CPU-only machines it will
> still work but be slow depending on dataset size.

## Step 3: running the web app

New files added:

```
app/
├── streamlit_app.py   <- the web app itself
└── disease_info.py     <- disease name -> description + sustainable treatment tip
```

**What it does:**
- Upload a leaf photo (jpg/jpeg/png)
- Model predicts the disease class + confidence score
- Shows a short description and a **sustainable / low-chemical treatment tip**
- Shows top-3 predictions (expandable) for transparency
- Warns you if confidence is low (encourages a clearer photo)

**To run it (after training a model in Step 2):**
```bash
streamlit run app/streamlit_app.py
```
This opens the app in your browser (usually at `http://localhost:8501`).

**Important:** `app/disease_info.py` currently covers a starter set of classes
(Tomato, Potato, Corn, Apple — common PlantVillage classes). Any class not
listed yet still works — the app shows a generic fallback message instead of
crashing.

## Step 4: full disease knowledge base

`app/disease_info.py` now covers **all 38 classes** of the standard
PlantVillage dataset, across 14 crops: Apple, Blueberry, Cherry, Corn (Maize),
Grape, Orange, Peach, Pepper (Bell), Potato, Raspberry, Soybean, Squash,
Strawberry, and Tomato.

Each entry includes:
- A plain-language **description** of the disease
- A **sustainable / low-chemical treatment** recommendation (organic sprays,
  crop rotation, pruning, sanitation — no heavy synthetic pesticide advice)

The app's sidebar now also shows how many classes are covered and lists them,
which is handy for a thesis demo/screenshot.

**Important:** if your actual dataset uses different class folder names than
the standard PlantVillage naming (e.g. you renamed folders, or used a
different dataset variant), the dictionary keys in `disease_info.py` must be
updated to match exactly — otherwise the app falls back to a generic message
for those classes (it won't crash, just won't show the detailed tip).

## Step 5: final polish

Added in this step:

- **`docs/PROJECT_DOCUMENTATION.md`** — thesis/FYP-ready content: abstract,
  problem statement, objectives, methodology, system architecture diagram,
  results table template, limitations, future work, and references template.
  Fill in the bracketed placeholders with your actual numbers once you've
  trained and evaluated the model.
- **`model/predict_single_image.py`** — a CLI tool to test a single image
  from the terminal without launching the full web app:
  ```bash
  python model/predict_single_image.py path/to/leaf.jpg
  ```
  Useful for quick sanity checks or generating result screenshots.
- **`.gitignore`** — keeps large dataset/model files out of version control
  if you push this to GitHub.

## Quick start (full pipeline, in order)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download PlantVillage dataset from Kaggle and place class folders in data/raw/

# 3. Split into train/val/test
python utils/prepare_dataset.py

# 4. Train the model (best run on a GPU, e.g. Google Colab)
python model/train.py

# 5. Evaluate on the test set
python model/evaluate.py

# 6. Launch the web app
streamlit run app/streamlit_app.py

# (optional) test a single image from the terminal
python model/predict_single_image.py path/to/leaf.jpg
```

## Troubleshooting

- **"Raw data folder not found" error** — make sure dataset class folders
  are directly inside `data/raw/` (no extra nested folder in between).
- **"No trained model found" warning in the app** — run `model/train.py`
  first; the app needs `model/plant_disease_model.h5` and
  `model/class_indices.json` to exist.
- **Training is very slow** — you're likely on CPU only. Use Google Colab's
  free GPU runtime for much faster training, then download the resulting
  `model/` folder back into this project.
- **A predicted class shows a generic message instead of a detailed tip** —
  your dataset's folder names don't exactly match the keys in
  `app/disease_info.py`. Check `data/raw/` folder names against the keys
  in that file and adjust as needed.

## Project status

All 5 planned steps are complete. The project is a working end-to-end
pipeline: dataset preparation → model training/evaluation → web app with
sustainable treatment recommendations → thesis documentation. From here,
any further work (e.g. expanding to a new dataset, adding new crops, mobile
deployment) is optional enhancement rather than a missing piece.
