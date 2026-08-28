"""
disease_info.py
----------------
Maps predicted class names (PlantVillage naming convention) to human-readable
info: disease name, short description, and a sustainable / low-chemical
treatment recommendation.

Covers all 38 classes of the standard PlantVillage dataset
(https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset).

NOTE: keys must exactly match the class/folder names produced by
utils/prepare_dataset.py (i.e. your data/raw/<class_name> folder names).
If your dataset uses different naming, update the keys here to match.
"""

DISEASE_INFO = {
    # ---------------- Apple ----------------
    "Apple___Apple_scab": {
        "display_name": "Apple - Apple Scab",
        "description": "Fungal disease causing olive-green to black scabby spots on leaves and fruit.",
        "treatment": "Rake and destroy fallen leaves in autumn to reduce spore sources. "
                      "Prune trees for better air circulation. Apply an organic sulfur "
                      "or copper fungicide spray during the early growing season.",
    },
    "Apple___Black_rot": {
        "display_name": "Apple - Black Rot",
        "description": "Fungal disease causing purple-bordered leaf spots and rotting fruit "
                        "with concentric rings.",
        "treatment": "Prune out dead or cankered wood and destroy mummified fruit. "
                      "Improve air circulation through proper spacing. Apply organic "
                      "copper fungicide during bloom in high-risk seasons.",
    },
    "Apple___Cedar_apple_rust": {
        "display_name": "Apple - Cedar Apple Rust",
        "description": "Fungal disease requiring a nearby cedar/juniper host; causes "
                        "bright orange spots on apple leaves.",
        "treatment": "Remove nearby juniper/cedar hosts if feasible, or increase distance "
                      "from them. Apply organic sulfur spray at bud break. Choose "
                      "rust-resistant apple varieties for new plantings.",
    },
    "Apple___healthy": {
        "display_name": "Apple - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Maintain regular pruning, balanced fertilization, and seasonal monitoring.",
    },

    # ---------------- Blueberry ----------------
    "Blueberry___healthy": {
        "display_name": "Blueberry - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Maintain acidic, well-drained soil and monitor for early pest/disease signs.",
    },

    # ---------------- Cherry ----------------
    "Cherry_(including_sour)___Powdery_mildew": {
        "display_name": "Cherry - Powdery Mildew",
        "description": "Fungal disease producing white powdery patches on leaves and shoots.",
        "treatment": "Improve air circulation via pruning. Apply organic sulfur or "
                      "potassium bicarbonate spray at first sign of infection. Avoid "
                      "excess nitrogen fertilization, which encourages susceptible new growth.",
    },
    "Cherry_(including_sour)___healthy": {
        "display_name": "Cherry - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Continue routine pruning and monitoring for pests and disease.",
    },

    # ---------------- Corn (maize) ----------------
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "display_name": "Corn - Gray Leaf Spot",
        "description": "Fungal disease causing rectangular gray-brown lesions on leaves, "
                        "worsened by humid conditions and crop residue.",
        "treatment": "Practice crop rotation with non-host crops. Till under or remove "
                      "infected crop residue after harvest. Choose resistant hybrids "
                      "and ensure adequate plant spacing for airflow.",
    },
    "Corn_(maize)___Common_rust_": {
        "display_name": "Corn - Common Rust",
        "description": "Fungal disease producing reddish-brown pustules on both leaf surfaces.",
        "treatment": "Plant rust-resistant corn hybrids where possible. Remove volunteer "
                      "corn plants that can harbor spores. Apply organic sulfur-based "
                      "fungicide if infection is severe and appears early in the season.",
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "display_name": "Corn - Northern Leaf Blight",
        "description": "Fungal disease causing long, cigar-shaped gray-green lesions on leaves.",
        "treatment": "Rotate crops and till crop residue to reduce spore survival. Choose "
                      "resistant hybrids. Avoid dense planting to improve air circulation "
                      "and reduce leaf wetness duration.",
    },
    "Corn_(maize)___healthy": {
        "display_name": "Corn (Maize) - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Continue crop rotation, balanced fertilization, and routine scouting.",
    },

    # ---------------- Grape ----------------
    "Grape___Black_rot": {
        "display_name": "Grape - Black Rot",
        "description": "Fungal disease causing circular brown leaf spots and shriveled, "
                        "mummified fruit.",
        "treatment": "Remove and destroy mummified fruit and infected leaves. Prune for "
                      "good air circulation. Apply organic copper or sulfur fungicide "
                      "starting early in the growing season.",
    },
    "Grape___Esca_(Black_Measles)": {
        "display_name": "Grape - Esca (Black Measles)",
        "description": "Complex fungal trunk disease causing striped/spotted leaves and "
                        "spotted, shriveled berries.",
        "treatment": "Prune out and destroy infected wood during dry weather to limit "
                      "spread. Avoid large pruning wounds. Ensure good vineyard drainage "
                      "and avoid vine stress where possible.",
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "display_name": "Grape - Leaf Blight (Isariopsis Leaf Spot)",
        "description": "Fungal disease causing brown angular spots on leaves that can "
                        "lead to early defoliation.",
        "treatment": "Remove fallen infected leaves at season end. Improve canopy "
                      "airflow through pruning. Apply organic copper-based fungicide "
                      "during humid periods.",
    },
    "Grape___healthy": {
        "display_name": "Grape - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Maintain canopy management and routine vineyard monitoring.",
    },

    # ---------------- Orange ----------------
    "Orange___Haunglongbing_(Citrus_greening)": {
        "display_name": "Orange - Citrus Greening (Huanglongbing)",
        "description": "Serious bacterial disease spread by psyllid insects, causing "
                        "yellow shoots, mottled leaves, and misshapen bitter fruit. "
                        "No cure currently exists.",
        "treatment": "Remove and destroy infected trees to prevent spread. Control the "
                      "Asian citrus psyllid vector using approved organic insecticidal "
                      "soaps or oils. Use certified disease-free nursery stock for new "
                      "plantings, and consult local agricultural extension services promptly.",
    },

    # ---------------- Peach ----------------
    "Peach___Bacterial_spot": {
        "display_name": "Peach - Bacterial Spot",
        "description": "Bacterial disease causing small dark spots on leaves and fruit, "
                        "which can lead to leaf drop.",
        "treatment": "Choose resistant varieties for new plantings. Apply organic copper "
                      "spray during dormant season. Avoid overhead irrigation and excess "
                      "nitrogen, which increase susceptibility.",
    },
    "Peach___healthy": {
        "display_name": "Peach - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Continue balanced pruning, fertilization, and seasonal monitoring.",
    },

    # ---------------- Pepper (bell) ----------------
    "Pepper,_bell___Bacterial_spot": {
        "display_name": "Bell Pepper - Bacterial Spot",
        "description": "Bacterial disease causing small water-soaked spots on leaves "
                        "and fruit that turn dark and scabby.",
        "treatment": "Use certified disease-free seed/transplants. Avoid overhead "
                      "watering and working in wet fields. Apply organic copper spray "
                      "preventively, and rotate crops with non-solanaceous plants.",
    },
    "Pepper,_bell___healthy": {
        "display_name": "Bell Pepper - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Maintain balanced watering and regular monitoring for pests/disease.",
    },

    # ---------------- Potato ----------------
    "Potato___Early_blight": {
        "display_name": "Potato - Early Blight",
        "description": "Fungal disease causing dark, target-like spots on leaves, "
                        "typically starting on older foliage.",
        "treatment": "Remove infected foliage, ensure proper plant spacing for airflow, "
                      "apply neem oil or compost tea as an organic fungicide, and "
                      "practice 2-3 year crop rotation with non-solanaceous crops.",
    },
    "Potato___Late_blight": {
        "display_name": "Potato - Late Blight",
        "description": "Aggressive disease causing dark lesions on leaves and stems; "
                        "historically responsible for major crop losses.",
        "treatment": "Destroy infected plants promptly, avoid working in fields when wet, "
                      "use certified disease-free seed potatoes, and apply organic "
                      "copper-based fungicide preventively during humid periods.",
    },
    "Potato___healthy": {
        "display_name": "Potato - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Maintain balanced soil nutrition, proper hilling, and regular "
                      "field monitoring to catch issues early.",
    },

    # ---------------- Raspberry ----------------
    "Raspberry___healthy": {
        "display_name": "Raspberry - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Maintain good cane spacing for airflow and monitor regularly.",
    },

    # ---------------- Soybean ----------------
    "Soybean___healthy": {
        "display_name": "Soybean - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Continue crop rotation and routine field scouting.",
    },

    # ---------------- Squash ----------------
    "Squash___Powdery_mildew": {
        "display_name": "Squash - Powdery Mildew",
        "description": "Fungal disease producing white powdery patches on leaves, "
                        "reducing plant vigor and yield.",
        "treatment": "Improve air circulation via proper spacing. Apply organic "
                      "potassium bicarbonate or sulfur spray at first sign of infection. "
                      "Water at the base rather than overhead to keep foliage dry.",
    },

    # ---------------- Strawberry ----------------
    "Strawberry___Leaf_scorch": {
        "display_name": "Strawberry - Leaf Scorch",
        "description": "Fungal disease causing dark purplish spots that merge, giving "
                        "leaves a scorched appearance.",
        "treatment": "Remove and destroy infected leaves after harvest. Ensure good "
                      "airflow via proper plant spacing. Apply organic copper-based "
                      "fungicide during wet periods, and avoid overhead irrigation.",
    },
    "Strawberry___healthy": {
        "display_name": "Strawberry - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Maintain mulching, balanced watering, and routine monitoring.",
    },

    # ---------------- Tomato ----------------
    "Tomato___Bacterial_spot": {
        "display_name": "Tomato - Bacterial Spot",
        "description": "Bacterial disease causing small dark, water-soaked spots on "
                        "leaves and fruit.",
        "treatment": "Use certified disease-free seed/transplants. Avoid overhead "
                      "watering and handling wet plants. Apply organic copper spray "
                      "preventively, and rotate crops with non-solanaceous plants.",
    },
    "Tomato___Early_blight": {
        "display_name": "Tomato - Early Blight",
        "description": "A fungal disease causing dark concentric spots on older leaves, "
                        "often starting from the bottom of the plant.",
        "treatment": "Remove and destroy infected lower leaves. Improve air circulation "
                      "by spacing plants properly. Apply neem oil or a copper-based "
                      "organic fungicide as a preventive spray. Rotate crops yearly "
                      "and avoid overhead watering to reduce leaf wetness.",
    },
    "Tomato___Late_blight": {
        "display_name": "Tomato - Late Blight",
        "description": "A fast-spreading fungal-like disease causing water-soaked, "
                        "dark blotches on leaves and stems, especially in cool, wet weather.",
        "treatment": "Remove and destroy infected plants immediately to stop spread. "
                      "Avoid overhead irrigation. Apply copper-based organic fungicide "
                      "at first sign of disease. Choose resistant varieties next season "
                      "and ensure good field drainage.",
    },
    "Tomato___Leaf_Mold": {
        "display_name": "Tomato - Leaf Mold",
        "description": "Fungal disease favored by high humidity, causing yellow spots "
                        "on upper leaf surfaces and olive-green mold underneath.",
        "treatment": "Improve greenhouse/field ventilation to reduce humidity. Avoid "
                      "overhead watering. Space plants properly and remove lower "
                      "infected leaves. Apply organic copper fungicide if severe.",
    },
    "Tomato___Septoria_leaf_spot": {
        "display_name": "Tomato - Septoria Leaf Spot",
        "description": "Fungal disease causing many small circular spots with dark "
                        "borders and gray centers on lower leaves.",
        "treatment": "Remove infected lower leaves promptly. Mulch to prevent soil "
                      "splash onto foliage. Apply organic copper fungicide preventively, "
                      "and rotate crops with non-solanaceous plants.",
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "display_name": "Tomato - Two-Spotted Spider Mite",
        "description": "Tiny pest causing stippled, yellowing leaves and fine webbing, "
                        "especially in hot, dry conditions.",
        "treatment": "Spray plants with a strong jet of water to dislodge mites. Apply "
                      "insecticidal soap or neem oil, focusing on leaf undersides. "
                      "Introduce or conserve natural predators like ladybugs where possible.",
    },
    "Tomato___Target_Spot": {
        "display_name": "Tomato - Target Spot",
        "description": "Fungal disease causing brown lesions with concentric rings, "
                        "resembling a target, on leaves and fruit.",
        "treatment": "Remove infected plant debris. Improve air circulation through "
                      "proper spacing and pruning. Apply organic copper-based fungicide "
                      "preventively during humid conditions.",
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "display_name": "Tomato - Yellow Leaf Curl Virus",
        "description": "Viral disease spread by whiteflies, causing upward leaf curling, "
                        "yellowing, and stunted growth.",
        "treatment": "Control whitefly populations using yellow sticky traps and "
                      "insecticidal soap. Remove and destroy infected plants to reduce "
                      "virus reservoirs. Use reflective mulches and resistant varieties "
                      "where available.",
    },
    "Tomato___Tomato_mosaic_virus": {
        "display_name": "Tomato - Mosaic Virus",
        "description": "Viral disease causing mottled light/dark green patterns and "
                        "distorted leaves.",
        "treatment": "Remove and destroy infected plants — there is no cure. Wash hands "
                      "and tools after handling infected plants, as the virus spreads "
                      "easily by contact. Use resistant varieties and certified "
                      "virus-free seed for future planting.",
    },
    "Tomato___healthy": {
        "display_name": "Tomato - Healthy",
        "description": "No visible signs of disease detected.",
        "treatment": "Continue good practices: balanced watering, crop rotation, "
                      "and regular monitoring for early signs of pests or disease.",
    },
}


# Generic fallback used when the predicted class isn't in the dictionary above
# (e.g. you added new classes to your dataset but haven't documented them yet).
DEFAULT_INFO = {
    "display_name": None,   # filled in dynamically with the raw class name
    "description": "Detailed information for this specific class hasn't been "
                    "added to the knowledge base yet.",
    "treatment": "General sustainable practice: isolate the affected plant, remove "
                 "visibly diseased leaves, avoid overhead watering, and consult a "
                 "local agricultural extension office for a targeted, low-chemical "
                 "treatment plan.",
}


def get_disease_info(class_name):
    """
    Returns a dict with display_name, description, and treatment for the
    given raw class name. Falls back to a generic entry if the class isn't
    in the knowledge base yet, so the app never crashes on an unmapped class.
    """
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]

    fallback = DEFAULT_INFO.copy()
    fallback["display_name"] = class_name.replace("___", " - ").replace("_", " ")
    return fallback


def list_covered_classes():
    """Returns the list of class names currently documented in the knowledge base."""
    return sorted(DISEASE_INFO.keys())
