# Engine Simulator - Complete Command Reference

This document contains all working commands for the three simulators:
- Human Body Simulator
- Plant Simulator
- Physics Simulator

## Human Body Simulator Commands

### List and Inspect
```bash
# List all body systems
python -m human_body_simulator.cli list-systems

# List parts in a specific system
python -m human_body_simulator.cli list-parts --system Circulatory
python -m human_body_simulator.cli list-parts --system Nervous
python -m human_body_simulator.cli list-parts --system Digestive

# Inspect specific body parts
python -m human_body_simulator.cli inspect --part Heart
python -m human_body_simulator.cli inspect --part Brain
python -m human_body_simulator.cli inspect --part Stomach
python -m human_body_simulator.cli inspect --part Kidney
```

### Process Simulations
```bash
# Simulate physiological processes
python -m human_body_simulator.cli simulate --process blood_flow
python -m human_body_simulator.cli simulate --process digestion
python -m human_body_simulator.cli simulate --process respiration
python -m human_body_simulator.cli simulate --process nervous_signal
```

---

## Plant Simulator Commands

### List and Inspect
```bash
# List plant systems
python -m plant_simulator.cli list-systems

# List parts in plant systems
python -m plant_simulator.cli list-parts --system Reproductive
python -m plant_simulator.cli list-parts --system Photosynthetic
python -m plant_simulator.cli list-parts --system Vascular

# List marijuana varieties
python -m plant_simulator.cli list-varieties

# Inspect marijuana varieties
python -m plant_simulator.cli inspect-variety --variety "Cannabis Sativa"
python -m plant_simulator.cli inspect-variety --variety "Cannabis Indica"
python -m plant_simulator.cli inspect-variety --variety "Cannabis Ruderalis"
```

### Explain Terms
```bash
# Explain plant terms
python -m plant_simulator.cli explain --term Photoperiod --category plant
python -m plant_simulator.cli explain --term Autoflower --category plant
python -m plant_simulator.cli explain --term Trichomes --category plant
python -m plant_simulator.cli explain --term Cannabinoids --category plant

# Explain cloning terms
python -m plant_simulator.cli explain --term Clone --category cloning
python -m plant_simulator.cli explain --term Mother Plant --category cloning
python -m plant_simulator.cli explain --term Auxin --category cloning
python -m plant_simulator.cli explain --term Meristem --category cloning
```

### Growing Stages
```bash
# List growing stages
python -m plant_simulator.cli list-stages

# Get stage information
python -m plant_simulator.cli stage-info --stage Germination
python -m plant_simulator.cli stage-info --stage Vegetative
python -m plant_simulator.cli stage-info --stage Flowering
python -m plant_simulator.cli stage-info --stage Harvest
```

### Process Simulations
```bash
# Simulate plant processes
python -m plant_simulator.cli simulate --process cloning
python -m plant_simulator.cli simulate --process growing_cycle --variety "Cannabis Sativa"
python -m plant_simulator.cli simulate --process photosynthesis
python -m plant_simulator.cli simulate --process cannabinoid_production
```

### Compound Analysis
```bash
# List compounds
python -m plant_simulator.cli list-compounds
python -m plant_simulator.cli list-compounds --type cannabinoid
python -m plant_simulator.cli list-compounds --type terpene

# Analyze specific compounds
python -m plant_simulator.cli analyze-compound --compound THC
python -m plant_simulator.cli analyze-compound --compound CBD
python -m plant_simulator.cli analyze-compound --compound CBN
python -m plant_simulator.cli analyze-compound --compound Myrcene
python -m plant_simulator.cli analyze-compound --compound Limonene
```

### Cloning Tools
```bash
# Get cloning tips
python -m plant_simulator.cli cloning-tips
```

---

## Physics Simulator Commands

### Newton's Laws
```bash
# Explain Newton's laws
python -m physics_simulator.cli explain-law --law 1
python -m physics_simulator.cli explain-law --law 2
python -m physics_simulator.cli explain-law --law 3
```

### Integration Methods
```bash
# Explain integration methods
python -m physics_simulator.cli integration-method --method "Euler Integration"
python -m physics_simulator.cli integration-method --method "Verlet Integration"
python -m physics_simulator.cli integration-method --method "Runge-Kutta 4th Order"
python -m physics_simulator.cli integration-method --method "Semi-Implicit Euler"
```

### Simulations
```bash
# Euler integration simulation
python -m physics_simulator.cli simulate-euler --initial-pos 0 --initial-vel 0 --force 10 --mass 1 --steps 10

# Projectile motion
python -m physics_simulator.cli simulate-projectile --velocity 20 --angle 45 --height 0
python -m physics_simulator.cli simulate-projectile --velocity 30 --angle 60 --height 10

# Pendulum simulation
python -m physics_simulator.cli simulate-pendulum --length 1.0 --angle 30 --damping 0.0 --steps 100
python -m physics_simulator.cli simulate-pendulum --length 2.0 --angle 45 --damping 0.1 --steps 50

# Collision simulation
python -m physics_simulator.cli simulate-collision --mass1 1 --vel1 5 --mass2 1 --vel2 -3 --restitution 0.8
python -m physics_simulator.cli simulate-collision --mass1 2 --vel1 3 --mass2 1 --vel2 -2 --restitution 1.0
```

### Stability Testing
```bash
# Test integration stability (harmonic oscillator)
python -m physics_simulator.cli stability-test --omega 10 --method euler --steps 100
python -m physics_simulator.cli stability-test --omega 20 --method semi_implicit --steps 100
python -m physics_simulator.cli stability-test --omega 15 --method verlet --steps 100
```

### Advanced Analysis
```bash
# Constraint solver demonstration
python -m physics_simulator.cli constraint-solver --iterations 10
python -m physics_simulator.cli constraint-solver --iterations 20

# Complexity analysis (why physics engines are hard)
python -m physics_simulator.cli complexity-analysis

# Performance bottleneck analysis
python -m physics_simulator.cli performance-bottlenecks
```

---

## Quick Start Examples

### Getting Started
```bash
# See all available commands for each simulator
python -m human_body_simulator.cli --help
python -m plant_simulator.cli --help
python -m physics_simulator.cli --help
```

### Popular Commands
```bash
# Human body basics
python -m human_body_simulator.cli list-systems
python -m human_body_simulator.cli inspect --part Heart
python -m human_body_simulator.cli simulate --process blood_flow

# Plant/marijuana basics
python -m plant_simulator.cli list-varieties
python -m plant_simulator.cli explain --term Clone --category cloning
python -m plant_simulator.cli simulate --process cloning
python -m plant_simulator.cli cloning-tips

# Physics basics
python -m physics_simulator.cli explain-law --law 2
python -m physics_simulator.cli simulate-projectile --velocity 25 --angle 45
python -m physics_simulator.cli complexity-analysis
```

### Advanced Examples
```bash
# Compare integration methods
python -m physics_simulator.cli stability-test --omega 10 --method euler --steps 50
python -m physics_simulator.cli stability-test --omega 10 --method verlet --steps 50

# Analyze cannabis compounds
python -m plant_simulator.cli analyze-compound --compound THC
python -m plant_simulator.cli analyze-compound --compound CBD

# Complex physics simulations
python -m physics_simulator.cli simulate-pendulum --length 1.5 --angle 60 --damping 0.05 --steps 200
python -m physics_simulator.cli simulate-collision --mass1 5 --vel1 2 --mass2 1 --vel2 -4 --restitution 0.9
```

---

## Command Categories by Simulator

### Human Body Simulator
- **Listing**: `list-systems`, `list-parts`
- **Inspection**: `inspect`
- **Simulation**: `simulate` (blood_flow, digestion, respiration, nervous_signal)

### Plant Simulator
- **Listing**: `list-systems`, `list-parts`, `list-varieties`, `list-stages`, `list-compounds`
- **Inspection**: `inspect-variety`, `stage-info`, `analyze-compound`
- **Explanation**: `explain` (plant terms, cloning terms)
- **Simulation**: `simulate` (cloning, growing_cycle, photosynthesis, cannabinoid_production)
- **Tools**: `cloning-tips`

### Physics Simulator
- **Education**: `explain-law`, `integration-method`
- **Simulation**: `simulate-euler`, `simulate-projectile`, `simulate-pendulum`, `simulate-collision`
- **Analysis**: `stability-test`, `constraint-solver`, `complexity-analysis`, `performance-bottlenecks`

---

## Notes
- All commands must be run from the project root directory
- Use `--help` with any command to see detailed options
- Most commands have customizable parameters (forces, masses, angles, etc.)
- Physics simulations demonstrate numerical integration challenges
- Plant simulator focuses on marijuana cultivation and cloning
- Human body simulator covers anatomy and physiology

This reference contains all working commands as of December 22, 2025.</content>
<parameter name="filePath">c:\Users\Abdul Hafiz\Desktop\engine simulator\commands.md