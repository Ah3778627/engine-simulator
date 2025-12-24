"""Data store for human body parts and systems.

This module contains a compact, extensible dictionary of body systems
and notable parts with short explanations, functions, and quick facts.
"""

BODY_SYSTEMS = {
    "Skeletal": ["Skull", "Femur", "Vertebra", "Rib"] ,
    "Muscular": ["Biceps", "Quadriceps", "Gluteus Maximus"],
    "Circulatory": ["Heart", "Arteries", "Veins", "Capillaries"],
    "Respiratory": ["Lungs", "Trachea", "Diaphragm"],
    "Digestive": ["Stomach", "Small Intestine", "Large Intestine", "Liver", "Pancreas"],
    "Nervous": ["Brain", "Spinal Cord", "Neuron"],
    "Sensory": ["Eye", "Ear", "Nose", "Tongue", "Skin"],
    "Urinary": ["Kidney", "Bladder"],
    "Endocrine": ["Thyroid", "Adrenal Gland", "Pituitary"],
    "Reproductive": ["Ovary", "Testis", "Uterus"]
}

BODY_PARTS = {
    # Circulatory
    "Heart": {
        "system": "Circulatory",
        "description": "A muscular organ that pumps blood through the circulatory system.",
        "functions": ["Pumps oxygenated blood to the body", "Maintains blood pressure"],
        "facts": ["Average adult heart rate: 60-100 bpm", "Has four chambers: two atria and two ventricles"]
    },
    "Arteries": {
        "system": "Circulatory",
        "description": "Blood vessels that carry blood away from the heart, usually oxygen-rich.",
        "functions": ["Deliver oxygen and nutrients to tissues"],
        "facts": ["High-pressure vessels with thick elastic walls"]
    },
    "Veins": {
        "system": "Circulatory",
        "description": "Blood vessels that return blood to the heart, often deoxygenated.",
        "functions": ["Return blood to heart", "Act as a blood reservoir"],
        "facts": ["Contain valves to prevent backflow in limbs"]
    },

    # Respiratory
    "Lungs": {
        "system": "Respiratory",
        "description": "Paired organs that exchange oxygen and carbon dioxide with the blood.",
        "functions": ["Gas exchange", "pH balance support"],
        "facts": ["Right lung has three lobes, left lung two (to accommodate the heart)"]
    },
    "Diaphragm": {
        "system": "Respiratory",
        "description": "A sheet of muscle that contracts to draw air into the lungs.",
        "functions": ["Primary muscle of inspiration"],
        "facts": ["Separates thoracic and abdominal cavities"]
    },

    # Digestive
    "Stomach": {
        "system": "Digestive",
        "description": "A sac-like organ that mechanically and chemically breaks down food.",
        "functions": ["Protein digestion", "Temporary food storage"],
        "facts": ["Produces hydrochloric acid (HCl) and pepsin enzyme"]
    },
    "Small Intestine": {
        "system": "Digestive",
        "description": "Primary site of nutrient absorption.",
        "functions": ["Absorb nutrients and minerals from food"],
        "facts": ["Has three segments: duodenum, jejunum, ileum"]
    },
    "Liver": {
        "system": "Digestive",
        "description": "Large metabolic organ that processes nutrients and detoxifies substances.",
        "functions": ["Detoxification", "Bile production", "Metabolism"],
        "facts": ["Can regenerate lost tissue"]
    },

    # Nervous
    "Brain": {
        "system": "Nervous",
        "description": "The central control organ for sensation, movement, cognition, and regulation.",
        "functions": ["Process sensory data", "Coordinate movement", "Cognition and emotion"],
        "facts": ["Contains ~86 billion neurons"]
    },
    "Spinal Cord": {
        "system": "Nervous",
        "description": "A bundle of nerve fibers that transmits signals between the brain and body.",
        "functions": ["Conveys motor and sensory signals", "Mediates reflexes"],
        "facts": ["Protected by vertebrae"]
    },

    # Skeletal
    "Skull": {
        "system": "Skeletal",
        "description": "Bony structure that protects the brain and supports facial structures.",
        "functions": ["Protects brain", "Supports sensory organs"],
        "facts": ["Made of multiple fused bones in adults"]
    },
    "Femur": {
        "system": "Skeletal",
        "description": "The thigh bone — the longest and strongest bone in the human body.",
        "functions": ["Supports weight during standing and walking"],
        "facts": ["Typical adult femur length: ~48 cm (varies)"]
    },

    # Muscular
    "Biceps": {
        "system": "Muscular",
        "description": "A two-headed muscle on the front of the upper arm that flexes the elbow.",
        "functions": ["Elbow flexion", "Supination of forearm"],
        "facts": ["Often used as an example muscle in anatomy"]
    },

    # Sensory organs
    "Eye": {
        "system": "Sensory",
        "description": "Organ of vision converting light into neural signals.",
        "functions": ["Detect light and color", "Support depth perception"],
        "facts": ["Retina contains photoreceptors called rods and cones"]
    },
    "Ear": {
        "system": "Sensory",
        "description": "Organ for hearing and balance.",
        "functions": ["Detect sound", "Maintain balance"],
        "facts": ["Inner ear contains the cochlea and vestibular apparatus"]
    },

    # Urinary
    "Kidney": {
        "system": "Urinary",
        "description": "Pair of organs that filter the blood and produce urine.",
        "functions": ["Filter waste", "Regulate electrolytes and blood pressure"],
        "facts": ["Contains ~1 million nephrons each"]
    },

    # Reproductive
    "Ovary": {
        "system": "Reproductive",
        "description": "Female gonad that produces ova (eggs) and hormones.",
        "functions": ["Produce eggs", "Secrete estrogen and progesterone"],
        "facts": ["Releases typically one oocyte per menstrual cycle"]
    },

    # Endocrine
    "Thyroid": {
        "system": "Endocrine",
        "description": "A gland that produces hormones regulating metabolism.",
        "functions": ["Produce thyroid hormones (T3/T4)", "Regulate metabolic rate"],
        "facts": ["Located anterior neck, shaped like a butterfly"]
    }
}
