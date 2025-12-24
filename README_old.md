Human Body Parts Simulator
==========================

Small, extensible Python project that simulates and explains human body parts and processes.

Quick start
-----------

1. Run from the project root:

```bash
python -m human_body_simulator.cli --help
```

2. Examples:

- List systems:

```bash
python -m human_body_simulator.cli list-systems
```

- List parts in a system:

```bash
python -m human_body_simulator.cli list-parts --system Circulatory
```

- Inspect a part:

```bash
python -m human_body_simulator.cli inspect --part Heart
```

- Simulate a process:

```bash
python -m human_body_simulator.cli simulate --process blood_flow
```

Available processes: blood_flow, digestion, respiration, nervous_signal

Project layout
--------------

- `human_body_simulator/` — package with data and simulator core
  - `data.py` — body systems and parts data
  - `simulator.py` — core simulator class
  - `cli.py` — command-line interface
  - `__init__.py` — package initialization
- `pyproject.toml` — Python project configuration
- `README.md` — this file

Extending data
---------------
Add or update entries in `human_body_simulator/data.py` to expand explanations and parts. The data structure supports:

- BODY_SYSTEMS: Dictionary mapping system names to lists of parts
- BODY_PARTS: Dictionary with detailed information for each part including system, description, functions, and facts

Adding new processes
--------------------
Add new simulation methods to the `Simulator` class in `simulator.py` following the pattern of existing `_simulate_*` methods, then update the `processes` dictionary in `simulate_process()`.

License
-------
This project is provided as an educational demo.
