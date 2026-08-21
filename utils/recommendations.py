"""
utils/recommendations.py
========================
Maps each classified tomato disease to a description and management recommendations.
"""

RECOMMENDATIONS = {
    "Tomato_Bacterial_Spot": {
        "display_name": "Tomato Bacterial Spot",
        "pathogen": "Xanthomonas species (X. euvesicatoria, X. vesicatoria, X. perforans, X. gardneri)",
        "description": (
            "Bacterial Spot causes small, water-soaked lesions on leaves that enlarge and turn "
            "brown with a yellow halo. Severely infected leaves turn yellow and fall off. "
            "The disease can also cause raised, scabby spots on fruits, reducing marketability."
        ),
        "symptoms": [
            "Small, dark, water-soaked spots on leaves with yellow halos",
            "Spots may merge, causing large necrotic areas",
            "Scabby, raised lesions on fruit surface",
            "Premature defoliation in severe infections",
        ],
        "management": [
            "Apply copper-based bactericides (e.g., Kocide 3000) at first sign of disease.",
            "Combine copper sprays with mancozeb for enhanced efficacy.",
            "Avoid overhead irrigation; use drip irrigation to reduce leaf wetness.",
            "Remove and destroy infected plant debris after harvest.",
            "Use certified disease-free or resistant tomato seeds and transplants.",
            "Practice crop rotation with non-solanaceous crops for at least 2 years.",
            "Avoid working in fields when plants are wet to prevent pathogen spread.",
        ],
        "severity": "Moderate to High",
    },

    "Tomato_Early_Blight": {
        "display_name": "Tomato Early Blight",
        "pathogen": "Alternaria solani",
        "description": (
            "Early Blight is one of the most common tomato diseases worldwide. It typically "
            "appears first on older, lower leaves as dark brown spots with concentric rings "
            "forming a characteristic 'target' or 'bullseye' pattern. Infected leaves yellow "
            "and drop, reducing photosynthetic capacity and yield."
        ),
        "symptoms": [
            "Dark brown spots with concentric rings (bullseye pattern) on older leaves",
            "Yellow chlorotic halo surrounding lesions",
            "Lesions may also appear on stems and fruit",
            "Progressive defoliation from the bottom of the plant upwards",
        ],
        "management": [
            "Apply fungicides containing chlorothalonil, mancozeb, or azoxystrobin preventively.",
            "Rotate fungicide classes to prevent resistance development.",
            "Stake plants and prune lower leaves to improve air circulation.",
            "Water at the base of plants early in the morning.",
            "Remove infected leaves and plant debris promptly.",
            "Apply balanced fertilisation — nitrogen-deficient plants are more susceptible.",
            "Rotate tomato crops with non-solanaceous crops for 2–3 years.",
        ],
        "severity": "Moderate",
    },

    "Tomato_Late_Blight": {
        "display_name": "Tomato Late Blight",
        "pathogen": "Phytophthora infestans",
        "description": (
            "Late Blight is one of the most destructive tomato and potato diseases, historically "
            "responsible for the Irish Famine. It spreads rapidly under cool, wet conditions "
            "and can destroy an entire crop within days if left unmanaged. Infected tissues "
            "exhibit a greasy, water-soaked appearance that quickly turns brown and rots."
        ),
        "symptoms": [
            "Large, irregular, greasy-looking dark brown lesions on leaves",
            "White, cottony sporulation visible on the underside of leaves in humid conditions",
            "Brown, firm rot on green or ripe fruits",
            "Dark, oily lesions on stems",
        ],
        "management": [
            "Apply protective fungicides (mancozeb, chlorothalonil) before disease onset during cool, wet weather.",
            "Use systemic fungicides (metalaxyl, cymoxanil) after infection is detected.",
            "Destroy infected plants immediately — do not compost.",
            "Avoid planting tomatoes near potatoes.",
            "Plant resistant varieties where available.",
            "Ensure wide plant spacing and good drainage to reduce humidity.",
            "Monitor weather forecasts and apply fungicides before predicted rain periods.",
        ],
        "severity": "Very High",
    },

    "Tomato_Leaf_Mold": {
        "display_name": "Tomato Leaf Mold",
        "pathogen": "Passalora fulva (formerly Cladosporium fulvum)",
        "description": (
            "Leaf Mold primarily affects tomatoes grown under humid greenhouse conditions "
            "but can also occur in the field. It causes pale green to yellow spots on the "
            "upper leaf surface, with olive-green to grey-brown velvety mould growth on "
            "the underside. Severe infections cause leaves to dry up and defoliate."
        ),
        "symptoms": [
            "Pale yellow spots on upper leaf surface",
            "Olive-green to brown velvety fungal growth on underside of leaves",
            "Infected leaves curl, wither, and drop",
            "Rarely affects fruit directly but reduces yield through defoliation",
        ],
        "management": [
            "Reduce relative humidity below 85% through ventilation and heating in greenhouses.",
            "Apply fungicides containing chlorothalonil, mancozeb, or copper hydroxide.",
            "Avoid overhead irrigation and wetting of foliage.",
            "Remove and destroy infected leaves and crop debris.",
            "Plant resistant varieties where available.",
            "Ensure adequate plant spacing to promote air circulation.",
        ],
        "severity": "Moderate",
    },

    "Tomato_Septoria_Leaf_Spot": {
        "display_name": "Tomato Septoria Leaf Spot",
        "pathogen": "Septoria lycopersici",
        "description": (
            "Septoria Leaf Spot is a very common foliar disease that typically appears "
            "after the first fruits have set. It causes numerous small, circular spots "
            "with a dark brown border and a lighter greyish centre. The disease progresses "
            "from the lower leaves upwards, leading to significant defoliation and reduced yield."
        ),
        "symptoms": [
            "Numerous small (2–4 mm) circular spots with dark margins and light grey centres",
            "Tiny black specks (pycnidia) visible in the centre of lesions",
            "Yellowing of infected leaves",
            "Progressive defoliation beginning from lower leaves",
        ],
        "management": [
            "Apply fungicides (chlorothalonil, mancozeb, copper-based products) at first sign of disease.",
            "Remove and destroy infected lower leaves as soon as symptoms appear.",
            "Stake plants and prune for air circulation.",
            "Avoid working with plants when wet.",
            "Practice crop rotation and remove solanaceous weed hosts.",
            "Use mulch to prevent soil splash that spreads spores to lower leaves.",
        ],
        "severity": "Moderate",
    },

    "Tomato_Spider_Mites": {
        "display_name": "Tomato Spider Mites (Two-Spotted Spider Mite)",
        "pathogen": "Tetranychus urticae (Arthropod pest, not a fungal pathogen)",
        "description": (
            "Two-spotted spider mites are tiny arachnids that feed on the underside of "
            "tomato leaves, sucking cell contents and causing stippling, bronzing, and "
            "eventually leaf death. They thrive in hot, dry conditions and can rapidly "
            "build large populations. Fine webbing on leaves and shoots is a key indicator."
        ),
        "symptoms": [
            "Fine stippling or speckled yellowing on upper leaf surface",
            "Bronze or silvery discolouration of leaves",
            "Fine silken webbing on leaves and shoot tips",
            "Tiny moving specks visible on leaf undersides",
            "Premature leaf drop in severe infestations",
        ],
        "management": [
            "Apply miticides/acaricides such as abamectin, bifenazate, or spiromesifen.",
            "Introduce biological control agents such as Phytoseiulus persimilis (predatory mite).",
            "Avoid broad-spectrum insecticides that kill natural enemies.",
            "Maintain adequate irrigation — mites thrive in drought-stressed plants.",
            "Remove heavily infested plant parts.",
            "Use overhead sprinkler irrigation occasionally to knock mites off leaves.",
            "Monitor plants regularly, especially during hot, dry periods.",
        ],
        "severity": "Moderate to High",
    },

    "Tomato_Target_Spot": {
        "display_name": "Tomato Target Spot",
        "pathogen": "Corynespora cassiicola",
        "description": (
            "Target Spot causes circular to irregular lesions on leaves with concentric "
            "rings similar to Early Blight, but distinguished by slightly different lesion "
            "characteristics and affected plant parts. It can cause significant defoliation "
            "and also affects stems and fruits."
        ),
        "symptoms": [
            "Circular spots with concentric rings on leaves (similar to but distinct from Early Blight)",
            "Dark brown lesions that may coalesce under high disease pressure",
            "Lesions on petioles and stems",
            "Slightly sunken, dark lesions on fruit",
        ],
        "management": [
            "Apply fungicides containing chlorothalonil, azoxystrobin, or tebuconazole.",
            "Prune lower leaves to improve air circulation and reduce humidity.",
            "Avoid overhead irrigation.",
            "Remove and destroy infected plant material.",
            "Rotate crops to break the disease cycle.",
        ],
        "severity": "Moderate",
    },

    "Tomato_Yellow_Leaf_Curl_Virus": {
        "display_name": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "pathogen": "Tomato Yellow Leaf Curl Virus — transmitted by Bemisia tabaci (whitefly)",
        "description": (
            "TYLCV is a devastating viral disease transmitted by the silverleaf whitefly "
            "(Bemisia tabaci). Infected plants exhibit severe stunting and upward curling "
            "of leaves with yellowing of leaf margins and interveinal areas. Early infection "
            "can result in near-total crop loss as affected plants produce little or no fruit."
        ),
        "symptoms": [
            "Upward curling and cupping of young leaves",
            "Yellowing of leaf margins and interveinal areas",
            "Severe stunting of infected plants",
            "Flowers may drop without setting fruit",
            "Plants infected early in the season may produce no marketable yield",
        ],
        "management": [
            "There is no cure — remove and destroy infected plants immediately to prevent spread.",
            "Control whitefly vectors using insecticides (imidacloprid, thiamethoxam) or neonicotinoids.",
            "Use yellow sticky traps to monitor and reduce whitefly populations.",
            "Plant TYLCV-resistant or tolerant tomato varieties.",
            "Use reflective silver mulches to repel whiteflies.",
            "Install insect-proof nets in greenhouse production.",
            "Avoid planting near infected fields or during peak whitefly population periods.",
        ],
        "severity": "Very High",
    },

    "Tomato_Mosaic_Virus": {
        "display_name": "Tomato Mosaic Virus (ToMV)",
        "pathogen": "Tomato Mosaic Virus — mechanically transmitted",
        "description": (
            "Tomato Mosaic Virus causes a characteristic mosaic pattern of light and dark "
            "green areas on leaves, often with leaf distortion and puckering. Unlike TYLCV, "
            "ToMV is mechanically transmitted through contaminated tools, hands, and plant "
            "contact, and can persist in soil and plant debris for extended periods."
        ),
        "symptoms": [
            "Mosaic pattern of light and dark green mottling on leaves",
            "Leaf distortion, curling, and puckering",
            "Stunted plant growth",
            "Pale yellow-green discolouration",
            "Reduced fruit set and distorted fruits",
        ],
        "management": [
            "There is no chemical cure — prevent infection through strict hygiene practices.",
            "Sterilise tools with 10% bleach solution or 70% alcohol before and after use.",
            "Wash hands thoroughly before handling plants.",
            "Remove and destroy infected plants.",
            "Control aphid and other insect vectors.",
            "Use virus-free certified seed or resistant varieties.",
            "Do not use tobacco products near plants — tobacco can carry related viruses.",
        ],
        "severity": "Moderate to High",
    },

    "Tomato_Healthy": {
        "display_name": "Healthy Tomato Plant",
        "pathogen": "None — plant appears healthy",
        "description": (
            "The submitted leaf image shows no detectable signs of disease. The plant "
            "appears to be in good health. Continue current crop management practices "
            "and monitor regularly for early signs of disease or pest activity."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves appear uniformly green with no lesions, spots, or discolouration",
        ],
        "management": [
            "Continue regular scouting — inspect plants at least twice per week.",
            "Maintain balanced fertilisation (especially potassium for disease resistance).",
            "Use drip irrigation and avoid wetting foliage.",
            "Apply preventive fungicide sprays during high-risk weather periods (cool, humid conditions).",
            "Maintain proper plant spacing for good air circulation.",
            "Practice crop rotation and remove crop debris after harvest.",
        ],
        "severity": "None",
    },
}


def get_recommendation(class_name: str) -> dict:
    """Return recommendation dict for a given class name."""
    return RECOMMENDATIONS.get(
        class_name,
        {
            "display_name": class_name.replace("_", " "),
            "pathogen": "Unknown",
            "description": "No information available for this classification.",
            "symptoms": [],
            "management": ["Consult a local agricultural extension officer."],
            "severity": "Unknown",
        },
    )
