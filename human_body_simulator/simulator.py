"""Core simulator for human body parts and processes."""

from .data import BODY_SYSTEMS, BODY_PARTS


class Simulator:
    """Simulator for human body systems and parts."""

    def __init__(self):
        """Initialize the simulator with body data."""
        self.systems = BODY_SYSTEMS
        self.parts = BODY_PARTS

    def list_systems(self):
        """Return a list of all body systems."""
        return list(self.systems.keys())

    def list_parts_in_system(self, system):
        """Return a list of parts in a given system."""
        if system not in self.systems:
            raise ValueError(f"System '{system}' not found.")
        return self.systems[system]

    def inspect_part(self, part_name):
        """Return detailed information about a body part."""
        if part_name not in self.parts:
            raise ValueError(f"Part '{part_name}' not found.")
        return self.parts[part_name]

    def simulate_process(self, process_name):
        """Simulate a physiological process."""
        processes = {
            "blood_flow": self._simulate_blood_flow,
            "digestion": self._simulate_digestion,
            "respiration": self._simulate_respiration,
            "nervous_signal": self._simulate_nervous_signal,
        }

        if process_name not in processes:
            raise ValueError(f"Process '{process_name}' not found.")

        return processes[process_name]()

    def _simulate_blood_flow(self):
        """Simulate blood circulation."""
        steps = [
            "1. Deoxygenated blood enters the right atrium from the vena cava.",
            "2. Blood passes through the tricuspid valve to the right ventricle.",
            "3. Right ventricle pumps blood to lungs via pulmonary artery.",
            "4. In lungs, blood picks up oxygen and releases CO2.",
            "5. Oxygenated blood returns to heart via pulmonary veins to left atrium.",
            "6. Blood passes through mitral valve to left ventricle.",
            "7. Left ventricle pumps oxygenated blood through aorta to body tissues.",
            "8. Blood delivers oxygen and nutrients, picks up CO2 and waste.",
            "9. Deoxygenated blood returns to heart via vena cava, cycle repeats."
        ]
        return "\n".join(steps)

    def _simulate_digestion(self):
        """Simulate digestive process."""
        steps = [
            "1. Food enters mouth, mechanical breakdown begins with chewing.",
            "2. Saliva (amylase enzyme) starts carbohydrate digestion.",
            "3. Food travels down esophagus to stomach via peristalsis.",
            "4. Stomach adds HCl acid and pepsin, breaks down proteins.",
            "5. Chyme (partially digested food) moves to small intestine.",
            "6. Pancreas secretes enzymes, liver produces bile for fat digestion.",
            "7. Nutrients absorbed through intestinal walls into bloodstream.",
            "8. Waste moves to large intestine for water absorption.",
            "9. Remaining waste forms feces, eliminated through rectum/anus."
        ]
        return "\n".join(steps)

    def _simulate_respiration(self):
        """Simulate respiratory process."""
        steps = [
            "1. Air enters nostrils, filtered and warmed.",
            "2. Air travels through pharynx and larynx to trachea.",
            "3. Trachea branches into bronchi, then bronchioles.",
            "4. Air reaches alveoli (air sacs) in lungs.",
            "5. Oxygen diffuses from alveoli into pulmonary capillaries.",
            "6. Carbon dioxide diffuses from capillaries into alveoli.",
            "7. Oxygen-rich blood returns to heart for circulation.",
            "8. Diaphragm and intercostal muscles contract for inhalation.",
            "9. Muscles relax for exhalation, cycle repeats."
        ]
        return "\n".join(steps)

    def _simulate_nervous_signal(self):
        """Simulate nervous signal transmission."""
        steps = [
            "1. Stimulus activates sensory receptor (e.g., touch on skin).",
            "2. Receptor generates action potential in sensory neuron.",
            "3. Signal travels along axon to spinal cord/brain.",
            "4. In CNS, signal processed and motor response planned.",
            "5. Motor neuron carries signal from CNS to effector muscle.",
            "6. Neurotransmitter released at neuromuscular junction.",
            "7. Muscle fiber depolarizes, contracts (muscle response).",
            "8. Signal transmission occurs in milliseconds.",
            "9. Feedback loops maintain homeostasis."
        ]
        return "\n".join(steps)