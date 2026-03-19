TOMATO_POTATO_DISEASES = {
    'tomato': {
        'healthy': {
            'symptoms': ['green_uniform_color', 'no_spots', 'normal_texture'],
            'treatment': 'Continue preventive care program',
            'medicines': ['Neem Oil 1500 ppm @ 5ml/L', 'Trichoderma viride @ 5g/L'],
            'prevention': 'Regular monitoring, proper spacing, balanced nutrition, good sanitation practices',
            'improvement': 'Maintain optimal watering, apply organic matter, ensure adequate nutrition'
        },
        'early_blight': {
            'symptoms': ['concentric_rings', 'dark_spots', 'yellowing'],
            'treatment': 'Apply protective fungicide, improve air circulation',
            'medicines': ['Chlorothalonil 720 SC @ 2ml/L', 'Mancozeb 75% WP @ 2g/L', 'Azoxystrobin 23% SC @ 1ml/L'],
            'prevention': 'Remove infected leaves, improve air circulation, avoid overhead watering, practice crop rotation',
            'improvement': 'Apply balanced fertilizer, mulch around plants, ensure proper plant spacing, monitor regularly'
        },
        'late_blight': {
            'symptoms': ['water_soaked_lesions', 'white_mold', 'rapid_spread'],
            'treatment': 'URGENT: Apply systemic fungicide immediately',
            'medicines': ['Metalaxyl-M + Mancozeb @ 2.5g/L', 'Dimethomorph + Mancozeb @ 2g/L', 'Cymoxanil + Mancozeb @ 2g/L'],
            'prevention': 'Use disease-free seeds, ensure good drainage, avoid wet conditions, remove infected plants immediately',
            'improvement': 'Destroy infected plant debris, improve soil drainage, use resistant varieties, monitor weather conditions'
        },
        'bacterial_spot': {
            'symptoms': ['small_dark_spots', 'yellow_halos', 'defoliation'],
            'treatment': 'Apply copper bactericide, avoid overhead watering',
            'medicines': ['Copper Oxychloride 50% WP @ 3g/L', 'Streptomycin + Tetracycline @ 0.5g/L', 'Copper Hydroxide @ 3g/L'],
            'prevention': 'Use pathogen-free seeds, avoid overhead irrigation, disinfect tools, practice good sanitation',
            'improvement': 'Remove infected parts, improve air circulation, use drip irrigation, avoid high nitrogen'
        },
        'septoria_leaf_spot': {
            'symptoms': ['small_circular_spots', 'dark_centers', 'yellow_halos'],
            'treatment': 'Remove infected leaves, apply fungicide',
            'medicines': ['Chlorothalonil @ 2ml/L', 'Copper fungicide @ 3g/L', 'Mancozeb @ 2g/L'],
            'prevention': 'Remove infected leaves promptly, improve air circulation, avoid overhead watering, practice crop rotation',
            'improvement': 'Apply fungicide preventively, ensure proper spacing, maintain good plant hygiene, monitor regularly'
        },
        'mosaic_virus': {
            'symptoms': ['mottled_leaves', 'stunted_growth', 'distorted_leaves'],
            'treatment': 'Remove infected plants, control aphids',
            'medicines': ['No cure - prevention only', 'Imidacloprid for aphid control @ 0.5ml/L'],
            'prevention': 'Use virus-free seeds, control aphids and whiteflies, remove infected plants immediately, disinfect tools',
            'improvement': 'Plant resistant varieties, use row covers, practice good weed control, monitor for vectors'
        },
        'leaf_mold': {
            'symptoms': ['yellow_spots_upper', 'olive_green_lower', 'fuzzy_growth'],
            'treatment': 'Improve ventilation, reduce humidity',
            'medicines': ['Chlorothalonil @ 2ml/L', 'Copper Oxychloride @ 3g/L', 'Myclobutanil @ 1g/L'],
            'prevention': 'Improve air circulation, reduce humidity, avoid overhead watering, use resistant varieties',
            'improvement': 'Increase spacing between plants, use fans for air movement, monitor humidity levels, remove infected leaves'
        },
        'target_spot': {
            'symptoms': ['concentric_rings', 'brown_lesions', 'target_pattern'],
            'treatment': 'Apply fungicide, remove infected debris',
            'medicines': ['Azoxystrobin @ 1ml/L', 'Chlorothalonil @ 2ml/L', 'Propiconazole @ 1ml/L'],
            'prevention': 'Remove infected plant debris, improve air circulation, avoid overhead watering, practice crop rotation',
            'improvement': 'Apply fungicide preventively, ensure proper spacing, maintain good plant hygiene, monitor regularly'
        },
        'yellow_leaf_curl_virus': {
            'symptoms': ['upward_curling', 'yellowing', 'stunted_growth'],
            'treatment': 'Control whiteflies, remove infected plants',
            'medicines': ['No cure - Imidacloprid for whitefly @ 0.5ml/L', 'Thiamethoxam @ 0.3ml/L'],
            'prevention': 'Use virus-free seeds, control whiteflies, remove infected plants immediately, use row covers',
            'improvement': 'Plant resistant varieties, monitor whitefly populations, practice good weed control, use yellow sticky traps'
        },
        'bacterial_canker': {
            'symptoms': ['wilting', 'brown_streaks', 'cankers_on_stems'],
            'treatment': 'Remove infected plants, disinfect tools',
            'medicines': ['Copper compounds @ 3g/L', 'Streptomycin @ 0.5g/L'],
            'prevention': 'Use disease-free seeds, disinfect tools, avoid working with wet plants, practice crop rotation',
            'improvement': 'Remove infected plants immediately, avoid overhead irrigation, maintain proper plant spacing, monitor regularly'
        }
    },
    'potato': {
        'healthy': {
            'symptoms': ['green_uniform_color', 'no_spots', 'normal_texture'],
            'treatment': 'Continue preventive care program',
            'medicines': ['Neem Oil 1500 ppm @ 5ml/L', 'Trichoderma viride @ 5g/L'],
            'prevention': 'Regular monitoring, proper spacing, balanced nutrition, good sanitation practices',
            'improvement': 'Maintain optimal watering, apply organic matter, ensure adequate nutrition'
        },
        'early_blight': {
            'symptoms': ['target_spots', 'concentric_rings', 'leaf_yellowing'],
            'treatment': 'Apply fungicide at first symptoms',
            'medicines': ['Mancozeb 75% WP @ 2g/L', 'Chlorothalonil @ 2ml/L', 'Azoxystrobin @ 1ml/L'],
            'prevention': 'Remove infected leaves, improve air circulation, avoid overhead watering, practice crop rotation',
            'improvement': 'Apply balanced fertilizer, mulch around plants, ensure proper plant spacing, monitor regularly'
        },
        'late_blight': {
            'symptoms': ['dark_lesions', 'white_mold', 'rapid_wilting'],
            'treatment': 'Emergency fungicide application required',
            'medicines': ['Metalaxyl-M + Mancozeb @ 2.5g/L', 'Cymoxanil + Mancozeb @ 2g/L', 'Fosetyl Aluminium @ 2.5g/L'],
            'prevention': 'Use disease-free seed tubers, ensure good drainage, avoid wet conditions, remove infected plants immediately',
            'improvement': 'Destroy infected plant debris, improve soil drainage, use resistant varieties, monitor weather conditions'
        },
        'common_scab': {
            'symptoms': ['corky_lesions', 'rough_patches', 'crater_like_spots'],
            'treatment': 'Maintain soil pH 5.2-5.5, avoid lime',
            'medicines': ['No chemical treatment - cultural control only'],
            'prevention': 'Maintain acidic soil pH, use resistant varieties, practice crop rotation, avoid excessive irrigation',
            'improvement': 'Adjust soil pH to 5.2-5.5, use sulfur if needed, ensure proper drainage, avoid fresh manure'
        },
        'black_scurf': {
            'symptoms': ['black_spots', 'sclerotia', 'stem_cankers'],
            'treatment': 'Seed treatment, crop rotation',
            'medicines': ['Thiram @ 2g/kg seed', 'Carboxin @ 2g/kg seed'],
            'prevention': 'Use certified disease-free seed, practice crop rotation, avoid planting in infected soil, treat seeds before planting',
            'improvement': 'Treat seed tubers with fungicide, ensure proper soil drainage, maintain good field hygiene, monitor regularly'
        },
        'pink_rot': {
            'symptoms': ['pink_discoloration', 'soft_rot', 'watery_lesions'],
            'treatment': 'Improve drainage, avoid overwatering',
            'medicines': ['Metalaxyl @ 2.5g/L', 'Fosetyl Aluminium @ 2.5g/L'],
            'prevention': 'Improve soil drainage, avoid overwatering, use resistant varieties, practice crop rotation',
            'improvement': 'Ensure proper field drainage, avoid waterlogging, harvest when conditions are dry, store properly'
        },
        'powdery_scab': {
            'symptoms': ['raised_pustules', 'powdery_spores', 'corky_lesions'],
            'treatment': 'Avoid waterlogged conditions',
            'medicines': ['No effective chemical control'],
            'prevention': 'Improve soil drainage, avoid waterlogged conditions, use resistant varieties, practice crop rotation',
            'improvement': 'Ensure proper field drainage, avoid excessive irrigation, maintain good soil structure, monitor regularly'
        },
        'verticillium_wilt': {
            'symptoms': ['yellowing_lower_leaves', 'wilting', 'vascular_browning'],
            'treatment': 'Use resistant varieties, soil solarization',
            'medicines': ['No chemical cure - prevention only'],
            'prevention': 'Use resistant varieties, practice crop rotation, avoid planting in infected soil, maintain soil health',
            'improvement': 'Plant resistant varieties, practice long crop rotation, improve soil organic matter, avoid stress conditions'
        }
    }
}

def get_disease_info(plant_type, disease_name):
    """Get comprehensive disease information for tomato/potato only"""
    if plant_type in TOMATO_POTATO_DISEASES:
        if disease_name in TOMATO_POTATO_DISEASES[plant_type]:
            return TOMATO_POTATO_DISEASES[plant_type][disease_name]
    return None

def get_all_diseases_for_plant(plant_type):
    """Get all diseases for tomato or potato"""
    return list(TOMATO_POTATO_DISEASES.get(plant_type, {}).keys())

def get_supported_plants():
    """Get supported plant types (tomato, potato only)"""
    return ['tomato', 'potato']
