# Smart Plant Disease Detection for Sustainable Farming
### Project Documentation / FYP Report Content

> This document provides ready-to-adapt content for your thesis/FYP report.
> Fill in the bracketed placeholders (e.g. `[X]`) with your actual results
> once training and evaluation are complete.

---

## 1. Abstract

Plant diseases are a major cause of crop yield loss worldwide, and farmers —
especially in resource-limited settings — often lack quick access to expert
diagnosis. This project presents a **Smart Plant Disease Detection system**
that uses a deep learning model (transfer learning with MobileNetV2) to
identify plant diseases from leaf images and recommend **sustainable,
low-chemical treatment options**. The system is deployed as an interactive
web application built with Streamlit, allowing users to upload a leaf photo
and instantly receive a diagnosis, confidence score, and treatment
recommendation. The model was trained on the PlantVillage dataset, covering
[38] disease/health classes across [14] crop species, achieving a test
accuracy of **[X]%**.

---

## 2. Problem Statement

Manual identification of plant diseases requires expert agronomists, which
are often inaccessible or expensive for smallholder farmers, particularly in
rural or developing regions. Delayed or incorrect diagnosis leads to:

- Reduced crop yield and farmer income
- Overuse of chemical pesticides (applied "just in case"), harming soil
  health, biodiversity, and increasing production costs
- Environmental degradation from unnecessary or excessive chemical use

There is a need for an accessible, low-cost, AI-based tool that can quickly
and accurately diagnose plant diseases from a simple photo, while promoting
**sustainable farming practices** through environmentally-conscious
treatment recommendations.

---

## 3. Objectives

1. Develop an image classification model capable of accurately identifying
   plant diseases from leaf photographs.
2. Apply transfer learning to achieve high accuracy with a manageable
   training dataset and compute budget.
3. Build an accessible web interface for farmers/users to upload images and
   receive instant diagnoses.
4. Provide **sustainable treatment recommendations** (organic/low-chemical)
   rather than blanket pesticide advice, supporting environmentally
   responsible farming.
5. Evaluate model performance using standard classification metrics
   (accuracy, precision, recall, F1-score).

---

## 4. Methodology

### 4.1 Dataset
- **Source:** PlantVillage dataset (Kaggle)
- **Classes:** [38] classes covering [14] crop species (healthy + diseased leaves)
- **Total images:** [~54,000] (exact count depends on dataset variant used)
- **Split:** 70% train / 15% validation / 15% test (stratified per class,
  seeded for reproducibility)

### 4.2 Preprocessing
- Images resized to 224×224 pixels (MobileNetV2 input requirement)
- Pixel values normalized to [0, 1]
- Data augmentation applied to training set only: rotation, width/height
  shift, shear, zoom, and horizontal flip — to improve generalization to
  real-world (non-laboratory) leaf photos

### 4.3 Model Architecture
- **Base model:** MobileNetV2, pretrained on ImageNet (transfer learning)
- **Custom head:** Global Average Pooling → Dropout(0.3) → Dense(128,
  ReLU) → Dropout(0.2) → Dense(num_classes, Softmax)
- **Training strategy (two phases):**
  1. *Feature extraction:* base model frozen, only custom head trained
     ([10] epochs, learning rate 1e-3)
  2. *Fine-tuning:* top layers of base model unfrozen and trained at a
     lower learning rate (1e-5) to adapt pretrained features to leaf images
- **Optimizer:** Adam
- **Loss function:** Categorical cross-entropy
- **Regularization:** Dropout layers + early stopping on validation loss

### 4.4 Deployment
- Web application built with **Streamlit**
- User uploads a leaf image → image preprocessed identically to training
  pipeline → model predicts class + confidence → disease description and
  sustainable treatment tip retrieved from a curated knowledge base and
  displayed to the user

### 4.5 Sustainable Treatment Knowledge Base
A curated mapping (`app/disease_info.py`) links each predicted class to:
- A plain-language description of the disease
- A sustainability-focused treatment recommendation (e.g. neem oil, copper
  or sulfur-based organic fungicides, crop rotation, sanitation practices,
  biological pest control) rather than broad-spectrum synthetic pesticides

---

## 5. System Architecture

```
                ┌─────────────────────┐
                │   User (Browser)     │
                └──────────┬───────────┘
                           │ uploads leaf image
                           ▼
                ┌─────────────────────┐
                │  Streamlit Web App   │
                │ (app/streamlit_app.py)│
                └──────────┬───────────┘
                           │ preprocess image
                           ▼
                ┌─────────────────────┐
                │  Trained CNN Model   │
                │ (MobileNetV2 transfer)│
                └──────────┬───────────┘
                           │ predicted class + confidence
                           ▼
                ┌─────────────────────┐
                │ Disease Knowledge Base│
                │ (app/disease_info.py) │
                └──────────┬───────────┘
                           │ description + treatment
                           ▼
                ┌─────────────────────┐
                │  Result shown to user │
                └─────────────────────┘
```

---

## 6. Results

> Fill in after running `python model/evaluate.py` on your trained model.

| Metric | Value |
|---|---|
| Test Accuracy | **[X]%** |
| Test Loss | **[X]** |
| Macro Avg Precision | **[X]** |
| Macro Avg Recall | **[X]** |
| Macro Avg F1-score | **[X]** |

- Insert the full per-class classification report table from
  `model/evaluate.py` output here.
- Insert training/validation accuracy and loss curves (you can plot these
  from `model/training_history.json` using matplotlib).
- Insert a confusion matrix screenshot/plot for visual error analysis.
- Insert 2–3 screenshots of the Streamlit app in action (upload → prediction
  → treatment tip) as figures.

---

## 7. Discussion

- Which classes had the highest/lowest accuracy, and why (e.g. visually
  similar diseases across crops, class imbalance, image quality)?
- How did fine-tuning (Phase 2) compare to feature-extraction-only (Phase 1)
  in terms of accuracy improvement?
- How does the model handle real-world, non-laboratory photos (different
  lighting, backgrounds, angles) compared to the clean PlantVillage images?

---

## 8. Limitations

- Trained primarily on lab-condition images (plain backgrounds); accuracy
  may be lower on real field photos with cluttered backgrounds or poor
  lighting.
- Covers only the crops/diseases present in the PlantVillage dataset — does
  not generalize to diseases or crops outside this set.
- Treatment recommendations are general sustainable-practice guidance, not a
  substitute for a professional agronomist's field assessment, especially
  for severe or unusual infections.

---

## 9. Future Work

- Fine-tune on a locally-collected, field-condition image dataset for
  better real-world robustness.
- Add multi-language support (e.g. Urdu) for wider farmer accessibility.
- Convert model to TensorFlow Lite for offline mobile deployment in
  low-connectivity rural areas.
- Expand the knowledge base with regionally-specific treatment advice and
  local supplier/resource links.

---

## 10. Tools & Technologies

- **Language:** Python
- **Deep Learning:** TensorFlow / Keras
- **Model:** MobileNetV2 (transfer learning)
- **Web Framework:** Streamlit
- **Data handling:** NumPy, Pillow
- **Evaluation:** scikit-learn
- **Dataset:** PlantVillage (Kaggle)

---

## 11. References (template — fill in actual citations)

1. PlantVillage Dataset — Kaggle. `https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset`
2. Sandler, M. et al. "MobileNetV2: Inverted Residuals and Linear
   Bottlenecks." CVPR 2018.
3. Mohanty, S.P., Hughes, D.P., Salathé, M. "Using Deep Learning for
   Image-Based Plant Disease Detection." Frontiers in Plant Science, 2016.
4. [Add any additional papers/sources you cite in your report]
