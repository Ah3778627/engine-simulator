"""
Pendulum Simulator Package
An interactive graphical simulation demonstrating pendulum physics.
"""

from .pendulum_simulator import PendulumSimulator, PendulumType
from .data import (
    PENDULUM_DATA,
    PENDULUM_SCENARIOS,
    PENDULUM_EQUATIONS,
    calculate_period,
    calculate_energy,
    get_gravity_constant,
    validate_parameters
)

__version__ = "1.0.0"
__author__ = "AI Assistant"
__description__ = "Interactive pendulum physics simulator with graphical interface"

__all__ = [
    "PendulumSimulator",
    "PendulumType",
    "PENDULUM_DATA",
    "PENDULUM_SCENARIOS",
    "PENDULUM_EQUATIONS",
    "calculate_period",
    "calculate_energy",
    "get_gravity_constant",
    "validate_parameters"
]</content>
<parameter name="filePath">c:\Users\Abdul Hafiz\Desktop\engine simulator\pendulum_simulator\__init__.py