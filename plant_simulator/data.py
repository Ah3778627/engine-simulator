"""Data store for plant biology, focusing on marijuana (Cannabis) as primary example.

This module contains comprehensive data about plant systems, marijuana-specific information,
cloning techniques, and essential botanical terms.
"""

PLANT_SYSTEMS = {
    "Reproductive": ["Flowers", "Seeds", "Pollen", "Pistils", "Stamens"],
    "Vegetative": ["Leaves", "Stems", "Roots", "Buds"],
    "Photosynthetic": ["Chlorophyll", "Stomata", "Chloroplasts"],
    "Vascular": ["Xylem", "Phloem", "Cambium"],
    "Defensive": ["Trichomes", "Resins", "Terpenes"]
}

MARIJUANA_SPECIFICS = {
    "Cannabis Sativa": {
        "description": "Tall, narrow-leafed variety, typically grown outdoors, longer flowering time",
        "thc_content": "High THC, lower CBD",
        "effects": "Energizing, cerebral, creative",
        "uses": "Daytime use, appetite stimulation, pain relief"
    },
    "Cannabis Indica": {
        "description": "Short, broad-leafed variety, typically grown indoors, shorter flowering time",
        "thc_content": "Moderate THC, higher CBD",
        "effects": "Relaxing, sedative, body-focused",
        "uses": "Nighttime use, sleep aid, muscle relaxation"
    },
    "Cannabis Ruderalis": {
        "description": "Auto-flowering variety, short lifecycle, hardy and resilient",
        "thc_content": "Low THC, used in breeding",
        "effects": "Mild, primarily for breeding purposes",
        "uses": "Auto-flowering hybrids, outdoor growing in harsh conditions"
    }
}

PLANT_TERMS = {
    "Photoperiod": {
        "definition": "The duration of light and darkness in a 24-hour cycle that affects plant growth and flowering",
        "marijuana_context": "Cannabis is a photoperiod plant - it flowers when light cycles change to shorter days",
        "importance": "Critical for triggering flowering in marijuana plants"
    },
    "Autoflower": {
        "definition": "Plants that flower automatically based on age rather than light cycles",
        "marijuana_context": "Ruderalis-dominant strains that flower after 3-4 weeks regardless of light",
        "importance": "Allows multiple harvests per year, easier for beginners"
    },
    "Cannabinoids": {
        "definition": "Chemical compounds produced by cannabis plants that interact with the body's endocannabinoid system",
        "marijuana_context": "THC (psychoactive), CBD (non-psychoactive), CBN, CBG, and over 100 others",
        "importance": "Determine the plant's effects and medical properties"
    },
    "Terpenes": {
        "definition": "Aromatic compounds that give plants their scent and contribute to their effects",
        "marijuana_context": "Myrcene (sedating), Limonene (uplifting), Pinene (alertness), Linalool (relaxing)",
        "importance": "Influence the 'entourage effect' and therapeutic benefits"
    },
    "Trichomes": {
        "definition": "Tiny resin glands on plant surfaces that produce cannabinoids and terpenes",
        "marijuana_context": "Appear as crystal-like structures on buds, leaves, and sugar leaves",
        "importance": "Indicate potency and harvest readiness (milky/cloudy trichomes)"
    },
    "Node": {
        "definition": "The point on a stem where leaves, branches, or flowers emerge",
        "marijuana_context": "Where new growth occurs; important for training and cloning",
        "importance": "Site for cuttings during cloning process"
    },
    "Internode": {
        "definition": "The space between nodes on a plant stem",
        "marijuana_context": "Longer internodes in sativa varieties, shorter in indica",
        "importance": "Affects plant structure and training techniques"
    },
    "Cola": {
        "definition": "The main flowering cluster at the top of a cannabis plant",
        "marijuana_context": "The apical bud that grows largest and produces most flowers",
        "importance": "Primary harvest location, often most potent part of plant"
    },
    "Sugar Leaves": {
        "definition": "Small leaves that grow from the buds and are covered in trichomes",
        "marijuana_context": "Single-fingered leaves within the bud structure",
        "importance": "High in cannabinoids but often removed during manicuring"
    },
    "Fan Leaves": {
        "definition": "Large, primary leaves that grow from the main stem",
        "marijuana_context": "7-fingered leaves that provide energy through photosynthesis",
        "importance": "Essential for plant health but removed during flowering to increase airflow"
    }
}

CLONING_TERMS = {
    "Clone": {
        "definition": "A genetically identical copy of a plant created through vegetative propagation",
        "marijuana_context": "Cutting from a mother plant that grows into an exact genetic replica",
        "importance": "Preserves desirable traits, faster than growing from seed"
    },
    "Mother Plant": {
        "definition": "A mature, healthy plant kept in perpetual vegetative state for taking cuttings",
        "marijuana_context": "Female plant maintained under 18-24 hour light cycles to prevent flowering",
        "importance": "Source of all clones, ensures genetic consistency"
    },
    "Cutting": {
        "definition": "A section of plant tissue removed for propagation",
        "marijuana_context": "Stem section with at least one node, taken from mother plant",
        "importance": "Must include meristem tissue for successful rooting"
    },
    "Meristem": {
        "definition": "Undifferentiated plant tissue capable of cell division and growth",
        "marijuana_context": "Located at growing tips and axillary buds",
        "importance": "Essential for rooting - contains growth hormones and undifferentiated cells"
    },
    "Auxin": {
        "definition": "Plant hormone that promotes root development",
        "marijuana_context": "Naturally produced by plants, supplemented in cloning with rooting hormones",
        "importance": "Stimulates root formation in cuttings"
    },
    "Callus": {
        "definition": "Mass of undifferentiated cells that forms at the cut end of a cutting",
        "marijuana_context": "White, spongy tissue that precedes root formation",
        "importance": "Bridge between cutting and root development"
    },
    "Rooting Hormone": {
        "definition": "Chemical compound that stimulates root growth in cuttings",
        "marijuana_context": "IAA (Indole-3-acetic acid), NAA, IBA - natural or synthetic auxins",
        "importance": "Increases success rate and speed of rooting"
    },
    "Humidity Dome": {
        "definition": "Transparent cover that maintains high humidity around cuttings",
        "marijuana_context": "Plastic dome or bag that prevents transpiration while roots develop",
        "importance": "Reduces water loss, maintains 70-90% humidity for 7-14 days"
    },
    "Propagation": {
        "definition": "The process of creating new plants from existing plant material",
        "marijuana_context": "Cloning via cuttings, layering, or tissue culture",
        "importance": "Allows mass production of identical plants"
    },
    "Vegging": {
        "definition": "Maintaining plants in vegetative growth phase",
        "marijuana_context": "18-24 hour light cycles to keep plants from flowering",
        "importance": "Allows indefinite growth for mother plants and clone production"
    }
}

GROWING_STAGES = {
    "Germination": {
        "duration": "1-7 days",
        "description": "Seed absorbs water and sprouts, radicle emerges",
        "marijuana_context": "Seeds crack open, taproot grows downward",
        "requirements": "Warmth (70-85°F), moisture, darkness"
    },
    "Seedling": {
        "duration": "2-3 weeks",
        "description": "First true leaves emerge, plant establishes root system",
        "marijuana_context": "Cotyledons (seed leaves) provide initial energy",
        "requirements": "Gentle light, high humidity, mild nutrients"
    },
    "Vegetative": {
        "duration": "4-8 weeks (or longer)",
        "description": "Rapid growth phase, plant focuses on leaves and stems",
        "marijuana_context": "Plants can be kept here indefinitely for cloning",
        "requirements": "18-24 hour light, nitrogen-rich nutrients"
    },
    "Pre-flowering": {
        "duration": "1-2 weeks",
        "description": "Transition phase where plant prepares to flower",
        "marijuana_context": "Stretch occurs, plants show sex characteristics",
        "requirements": "12/12 light cycle, balanced nutrients"
    },
    "Flowering": {
        "duration": "8-11 weeks",
        "description": "Plant produces flowers/buds, focuses energy on reproduction",
        "marijuana_context": "Buds develop, trichomes form, cannabinoids produced",
        "requirements": "12/12 light cycle, phosphorus/potassium-rich nutrients"
    },
    "Harvest": {
        "description": "Plants are cut down and cured for consumption",
        "marijuana_context": "Timing based on trichome maturity (milky/cloudy/amber)",
        "requirements": "Proper drying (55-65°F, 45-55% humidity) and curing"
    }
}

CLONING_PROCESS = [
    "1. Select healthy mother plant in vegetative stage",
    "2. Choose stem section with at least 2-3 nodes, 4-6 inches long",
    "3. Use clean, sharp razor or scissors to cut at 45-degree angle below node",
    "4. Remove lower leaves, leaving 2-3 leaves at top",
    "5. Dip cut end in rooting hormone (powder or gel)",
    "6. Place cutting in propagation medium (rockwool, coco, or water)",
    "7. Cover with humidity dome, maintain 70-85°F and 70-90% humidity",
    "8. Provide 18-24 hours of gentle light (no direct sun)",
    "9. Roots should appear in 7-14 days",
    "10. Transplant to soil or hydroponic system when roots are 1-2 inches long",
    "11. Gradually acclimate to normal growing conditions"
]

MARIJUANA_COMPOUNDS = {
    "THC": {
        "full_name": "Tetrahydrocannabinol",
        "type": "Psychoactive cannabinoid",
        "effects": "Euphoria, altered perception, appetite stimulation",
        "medical_uses": "Pain relief, nausea reduction, appetite stimulation for cancer/AIDS patients"
    },
    "CBD": {
        "full_name": "Cannabidiol",
        "type": "Non-psychoactive cannabinoid",
        "effects": "Relaxation, anti-inflammatory, anti-anxiety",
        "medical_uses": "Epilepsy treatment, anxiety disorders, chronic pain, anti-inflammatory"
    },
    "CBN": {
        "full_name": "Cannabinol",
        "type": "Cannabinoid (degraded THC)",
        "effects": "Sedating, appetite stimulation",
        "medical_uses": "Sleep aid, appetite stimulation, pain relief"
    },
    "CBG": {
        "full_name": "Cannabigerol",
        "type": "Cannabinoid precursor",
        "effects": "Anti-inflammatory, antibacterial",
        "medical_uses": "Inflammatory bowel disease, antibacterial applications"
    },
    "Myrcene": {
        "full_name": "Beta-Myrcene",
        "type": "Sedating terpene",
        "effects": "Relaxation, sedation, enhanced THC effects",
        "notes": "Most common terpene in cannabis, also found in hops and lemongrass"
    },
    "Limonene": {
        "full_name": "D-Limonene",
        "type": "Uplifting terpene",
        "effects": "Mood elevation, stress relief, antibacterial",
        "notes": "Citrus scent, found in citrus fruits, enhances CBD absorption"
    },
    "Pinene": {
        "full_name": "Alpha-Pinene",
        "type": "Alertness terpene",
        "effects": "Mental clarity, anti-inflammatory, bronchodilation",
        "notes": "Pine scent, found in pine trees, may counteract THC short-term memory effects"
    },
    "Linalool": {
        "full_name": "Linalool",
        "type": "Relaxing terpene",
        "effects": "Anti-anxiety, sedation, anti-convulsant",
        "notes": "Lavender scent, found in lavender, may help with insomnia"
    }
}