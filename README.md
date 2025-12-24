# Science Simulators

Comprehensive Python project with simulators for biology and physics, focusing on educational exploration of complex scientific concepts.

## Simulators Available

### 1. Human Body Simulator
Simulates human anatomy, physiology, and medical processes.

### 2. Plant Simulator
Focuses on botany and marijuana cultivation, with detailed explanations of cloning and essential terms.

### 3. Physics Simulator
Demonstrates the complexity of physics engines in game development, covering Newton's laws, numerical integration, collision detection, and real-time simulation challenges.

### 4. Modern Pendulum Simulator (Web-Based)
Ultra-fast, sleek pendulum physics simulation with real-time HTML5 Canvas rendering, demonstrating chaotic systems and Lagrangian mechanics with a modern glassmorphism UI.

## Quick Start

### Human Body Simulator
```bash
# List body systems
python -m human_body_simulator.cli list-systems

# Inspect a body part
python -m human_body_simulator.cli inspect --part Heart

# Simulate blood circulation
python -m human_body_simulator.cli simulate --process blood_flow
```

### Plant Simulator
```bash
# List plant systems
python -m plant_simulator.cli list-systems

# Explain cloning terms
python -m plant_simulator.cli explain --term Clone --category cloning

# Simulate marijuana cloning process
python -m plant_simulator.cli simulate --process cloning

# Get cloning tips
python -m plant_simulator.cli cloning-tips

# Analyze cannabis compounds
python -m plant_simulator.cli analyze-compound --compound THC
```

### Physics Simulator
```bash
# Explain Newton's laws
python -m physics_simulator.cli explain-law --law 2

# Test numerical integration stability
python -m physics_simulator.cli stability-test --omega 20 --method euler

# Analyze why physics engines are complex
python -m physics_simulator.cli complexity-analysis

# Simulate projectile motion
python -m physics_simulator.cli simulate-projectile --velocity 30 --angle 60

# Demonstrate constraint solving
python -m physics_simulator.cli constraint-solver --iterations 10
```

### Pendulum Simulator
```bash
# Run text-based pendulum simulation
python pendulum_simulator/cli.py run --type simple --length 200 --angle 60

# Run visual pendulum simulation with matplotlib
python pendulum_simulator/cli.py visual --type double --length1 200 --length2 150 --angle1 60 --angle2 45

# Run in performance mode for slower computers
python pendulum_simulator/cli.py visual --type double --performance

# Analyze pendulum motion patterns
python pendulum_simulator/cli.py analyze --type simple --length 200 --angle 60 --steps 1000

# Compare different pendulum configurations
python pendulum_simulator/cli.py compare --length1 200 --length2 250 --angle 60
```

### Modern Pendulum Simulator (Web-Based)
```bash
# Run the ultra-fast web-based simulator
cd manim_pendulum_simulator
python server.py

# Then open: http://localhost:8000

# Or simply open manim_pendulum_simulator/index.html in your browser
```

## Physics Engine Focus

The physics simulator demonstrates why physics engines are not trivial to implement:

### Core Challenges:
- **Numerical Integration**: Stability vs accuracy trade-offs
- **Real-time Performance**: 60+ FPS with thousands of objects
- **Constraint Solving**: Joints, collisions, and contacts
- **Scale Problems**: Different physics for ragdolls vs orbital mechanics
- **Tuning Complexity**: No universal parameters

### Demonstrated Concepts:
- **Newton's Laws**: F=ma and their game development implications
- **Integration Methods**: Euler, Verlet, RK4 with stability analysis
- **Collision Detection**: Broad/narrow phase, GJK algorithm
- **Rigid Body Dynamics**: Torque, inertia tensors, angular momentum
- **Constraints & Joints**: Distance constraints, hinges, contact resolution

## Features

### Human Body Simulator
- **10 major body systems** (Skeletal, Muscular, Circulatory, etc.)
- **Detailed part inspection** with functions and facts
- **Process simulation** (blood flow, digestion, respiration, nervous signals)
- **Educational content** for anatomy and physiology

### Plant Simulator
- **5 plant systems** (Reproductive, Vegetative, Photosynthetic, etc.)
- **Marijuana varieties** (Sativa, Indica, Ruderalis)
- **Comprehensive botanical terms** (photoperiod, autoflower, cannabinoids, etc.)
- **Cloning terminology** and techniques
- **Growing stages** from germination to harvest
- **Compound analysis** (THC, CBD, terpenes)
- **Process simulations** (cloning, photosynthesis, cannabinoid production)
- **Essential cloning tips** for successful propagation

### Physics Simulator
- **Newton's laws** with game development context
- **Numerical integration** methods and stability analysis
- **Projectile motion** and pendulum simulations
- **Collision response** and constraint solving
- **Performance bottleneck analysis**
- **Real-time physics complexity** demonstration

### Pendulum Simulator
- **Simple and double pendulum** physics with Lagrangian mechanics
- **Real-time visualization** with matplotlib animations
- **Energy conservation** tracking and chaotic behavior demonstration
- **Interactive controls** (pause, reset, trail toggle, energy plot)
- **ASCII and visual modes** for different learning approaches
- **Numerical integration** stability and accuracy analysis
- **Chaotic systems** demonstration through double pendulum
- **Performance optimization** with adjustable frame rates and trail lengths

### Modern Pendulum Simulator (Web-Based)
- **Ultra-fast 60 FPS HTML5 Canvas** rendering with hardware acceleration
- **Modern glassmorphism UI** with gradient backgrounds and backdrop blur
- **Real-time parameter adjustment** with smooth interactive sliders
- **Responsive design** that works on all devices and screen sizes
- **Advanced trail rendering** with alpha blending and gradient effects
- **Glow effects** and smooth animations for professional appearance
- **Cross-platform compatibility** - runs in any modern web browser
- **No installation required** - single HTML file deployment

## Project Structure

```
science-simulators/
├── human_body_simulator/
│   ├── __init__.py
│   ├── data.py          # Body systems and parts data
│   ├── simulator.py     # Core simulator class
│   └── cli.py           # Command-line interface
├── plant_simulator/
│   ├── __init__.py
│   ├── data.py          # Plant systems and marijuana data
│   ├── simulator.py     # Plant simulator class
│   └── cli.py           # Plant CLI interface
├── physics_simulator/
│   ├── __init__.py
│   ├── data.py          # Physics concepts and equations
│   ├── simulator.py     # Physics simulator class
│   └── cli.py           # Physics CLI interface
├── pendulum_simulator/
│   ├── __init__.py
│   ├── pendulum_simulator.py        # Text-based simulator
│   ├── visual_pendulum_simulator.py # Matplotlib visual simulator
│   ├── cli.py                       # Unified CLI interface
│   └── data.py                      # Physics equations and scenarios
├── manim_pendulum_simulator/
│   ├── index.html                   # Modern web-based simulator
│   ├── server.py                    # Python web server
│   └── README.md                    # Simulator documentation
├── pyproject.toml       # Python project configuration
└── README.md           # This file
```

## Why Physics Engines Are Hard

Physics engines combine mathematics, computer science, and engineering:

### Mathematical Complexity:
- **Differential equations** requiring numerical solutions
- **Vector calculus** for 3D forces and torques
- **Linear algebra** for coordinate transformations
- **Optimization** for constraint satisfaction

### Computational Challenges:
- **Real-time constraints** (sub-millisecond per frame)
- **Numerical stability** over long simulation times
- **Memory efficiency** for thousands of objects
- **Parallel processing** for modern hardware

### Game Development Specifics:
- **Artistic feel** vs physical accuracy
- **Performance scaling** with object count
- **Deterministic behavior** for networking
- **Tuning complexity** for different game types

## Educational Focus

All simulators emphasize:
- **Scientific accuracy** with real concepts and equations
- **Educational value** through detailed explanations
- **Practical applications** in their respective fields
- **Complexity awareness** - showing why these systems are challenging

## License

Educational demo project.
<parameter name="filePath">c:\Users\Abdul Hafiz\Desktop\engine simulator\README.md
