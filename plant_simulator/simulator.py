"""Core simulator for plant biology, focusing on marijuana (Cannabis) cultivation."""

from .data import (
    PLANT_SYSTEMS, MARIJUANA_SPECIFICS, PLANT_TERMS, CLONING_TERMS,
    GROWING_STAGES, CLONING_PROCESS, MARIJUANA_COMPOUNDS
)


class PlantSimulator:
    """Simulator for plant biology and marijuana cultivation."""

    def __init__(self):
        """Initialize the plant simulator with botanical data."""
        self.plant_systems = PLANT_SYSTEMS
        self.marijuana_varieties = MARIJUANA_SPECIFICS
        self.plant_terms = PLANT_TERMS
        self.cloning_terms = CLONING_TERMS
        self.growing_stages = GROWING_STAGES
        self.cloning_process = CLONING_PROCESS
        self.compounds = MARIJUANA_COMPOUNDS

    def list_plant_systems(self):
        """Return a list of all plant systems."""
        return list(self.plant_systems.keys())

    def list_parts_in_system(self, system):
        """Return a list of parts in a given plant system."""
        if system not in self.plant_systems:
            raise ValueError(f"Plant system '{system}' not found.")
        return self.plant_systems[system]

    def list_marijuana_varieties(self):
        """Return a list of marijuana varieties."""
        return list(self.marijuana_varieties.keys())

    def inspect_marijuana_variety(self, variety):
        """Return detailed information about a marijuana variety."""
        if variety not in self.marijuana_varieties:
            raise ValueError(f"Marijuana variety '{variety}' not found.")
        return self.marijuana_varieties[variety]

    def explain_term(self, term_name, category="plant"):
        """Explain a botanical term."""
        if category == "plant":
            terms_dict = self.plant_terms
        elif category == "cloning":
            terms_dict = self.cloning_terms
        else:
            raise ValueError(f"Unknown category '{category}'. Use 'plant' or 'cloning'.")

        if term_name not in terms_dict:
            raise ValueError(f"Term '{term_name}' not found in {category} terms.")
        return terms_dict[term_name]

    def list_growing_stages(self):
        """Return a list of growing stages."""
        return list(self.growing_stages.keys())

    def get_stage_info(self, stage):
        """Return detailed information about a growing stage."""
        if stage not in self.growing_stages:
            raise ValueError(f"Growing stage '{stage}' not found.")
        return self.growing_stages[stage]

    def simulate_cloning_process(self):
        """Simulate the complete marijuana cloning process."""
        return "\n".join(self.cloning_process)

    def simulate_growing_cycle(self, variety="Cannabis Sativa"):
        """Simulate a complete growing cycle for a marijuana variety."""
        if variety not in self.marijuana_varieties:
            variety = "Cannabis Sativa"  # default

        variety_info = self.marijuana_varieties[variety]

        cycle = [
            f"Growing Cycle Simulation for {variety}",
            "=" * (25 + len(variety)),
            f"Variety: {variety}",
            f"Description: {variety_info['description']}",
            f"Typical Effects: {variety_info['effects']}",
            "",
            "Growth Stages:"
        ]

        for stage_name, stage_info in self.growing_stages.items():
            cycle.append(f"\n{stage_name} ({stage_info['duration']}):")
            cycle.append(f"  {stage_info['description']}")
            cycle.append(f"  Marijuana Context: {stage_info['marijuana_context']}")
            cycle.append(f"  Requirements: {stage_info['requirements']}")

        return "\n".join(cycle)

    def analyze_compound(self, compound):
        """Analyze a marijuana compound."""
        if compound not in self.compounds:
            raise ValueError(f"Compound '{compound}' not found.")
        return self.compounds[compound]

    def list_compounds_by_type(self, compound_type=None):
        """List compounds, optionally filtered by type."""
        if compound_type:
            return [name for name, info in self.compounds.items()
                   if compound_type.lower() in info['type'].lower()]
        return list(self.compounds.keys())

    def simulate_photosynthesis(self):
        """Simulate the photosynthesis process in plants."""
        steps = [
            "1. Light energy from sun reaches chlorophyll in leaf chloroplasts",
            "2. Light energy splits water molecules (H2O) into hydrogen and oxygen",
            "3. Oxygen (O2) is released as waste gas through stomata",
            "4. Hydrogen combines with carbon dioxide (CO2) from air",
            "5. Through complex reactions, glucose (C6H12O6) is produced",
            "6. Glucose is used for energy or converted to starch for storage",
            "7. Excess glucose forms cellulose for cell walls and structural support",
            "8. Process continues as long as light, water, and CO2 are available",
            "",
            "Marijuana Context:",
            "- High light intensity increases THC production",
            "- Blue spectrum light promotes vegetative growth",
            "- Red spectrum light triggers flowering",
            "- CO2 enrichment can increase yields by 20-30%"
        ]
        return "\n".join(steps)

    def simulate_cannabinoid_production(self):
        """Simulate cannabinoid biosynthesis in marijuana plants."""
        steps = [
            "1. Cannabigerolic acid (CBGA) is produced as the precursor molecule",
            "2. CBGA is converted to THCA, CBDA, or CBCA by specific enzymes",
            "3. THCA accumulates in trichomes during flowering",
            "4. Heat (decarboxylation) converts THCA to THC during consumption",
            "5. Similar process occurs for other cannabinoids (CBD, CBN, etc.)",
            "6. Terpenes are produced simultaneously in glandular trichomes",
            "7. Environmental factors affect cannabinoid profiles:",
            "   - Light spectrum influences THC:CBD ratios",
            "   - Temperature affects terpene production",
            "   - Stress can trigger increased cannabinoid production",
            "8. Harvest timing crucial - peak potency at 70-90% cloudy trichomes"
        ]
        return "\n".join(steps)

    def get_cloning_tips(self):
        """Return essential tips for successful marijuana cloning."""
        tips = [
            "🌱 CLONING SUCCESS TIPS:",
            "",
            "Preparation:",
            "• Use healthy mother plants 2-3 months old",
            "• Take cuttings from lower branches (more vigorous)",
            "• Use clean, sharp tools to prevent infection",
            "",
            "Cutting Technique:",
            "• Cut at 45-degree angle just below a node",
            "• Include 2-3 nodes on each cutting",
            "• Remove large fan leaves, keep small ones",
            "",
            "Rooting Environment:",
            "• Maintain 70-85°F (21-29°C) temperature",
            "• Keep humidity at 70-90% under dome",
            "• Use gentle light (18-24 hours) or indirect sunlight",
            "",
            "Rooting Medium:",
            "• Rockwool cubes: Sterile, holds moisture well",
            "• Coco coir: Natural, good drainage",
            "• Water: Simple but requires frequent changes",
            "",
            "Success Indicators:",
            "• White roots appear in 7-14 days",
            "• New growth indicates successful rooting",
            "• Wilted cuttings may be struggling - check humidity",
            "",
            "Common Mistakes to Avoid:",
            "• Overwatering (causes rot)",
            "• Too much light (burns cuttings)",
            "• Poor air circulation (mold growth)",
            "• Dirty tools (disease transmission)"
        ]
        return "\n".join(tips)