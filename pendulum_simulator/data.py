"""
Data and educational content for the Pendulum Simulator.
Contains physics equations, historical information, and simulation parameters.
"""

import math


# Pendulum physics data
PENDULUM_DATA = {
    "simple_pendulum": {
        "description": "A simple pendulum consists of a point mass (bob) attached to a massless string or rod.",
        "equation": "d^2theta/dt^2 + (g/L)sin(theta) = 0",
        "period_formula": "T = 2*pi*sqrt(L/g)",
        "small_angle_approximation": "d^2theta/dt^2 + (g/L)theta = 0",
        "approximate_period": "T = 2*pi*sqrt(L/g)",
        "variables": {
            "theta": "Angular displacement (radians)",
            "L": "Length of pendulum (meters)",
            "g": "Gravitational acceleration (m/s^2)",
            "T": "Period of oscillation (seconds)",
            "omega": "Angular frequency (rad/s)"
        }
    },

    "double_pendulum": {
        "description": "A double pendulum consists of two pendulums attached end to end, exhibiting chaotic behavior.",
        "equations": [
            "(m1+m2)L1 d^2theta1/dt^2 + m2 L2 d^2theta2/dt^2 cos(theta1-theta2) + m2 L2 (dtheta2/dt)^2 sin(theta1-theta2) + (m1+m2)g sin(theta1) = 0",
            "m2 L2 d^2theta2/dt^2 + m2 L1 d^2theta1/dt^2 cos(theta1-theta2) - m2 L1 (dtheta1/dt)^2 sin(theta1-theta2) + m2 g sin(theta2) = 0"
        ],
        "behavior": "Shows chaotic motion even with small initial displacements",
        "variables": {
            "theta1, theta2": "Angular displacements of first and second pendulums",
            "L1, L2": "Lengths of first and second pendulums",
            "m1, m2": "Masses of first and second bobs",
            "g": "Gravitational acceleration"
        }
    },

    "energy_concepts": {
        "potential_energy": "PE = mgh = mgL(1 - cos(theta))",
        "kinetic_energy": "KE = 1/2*m*L^2*(dtheta/dt)^2",
        "total_energy": "E = PE + KE = constant (in absence of damping)",
        "damping": "Energy loss due to air resistance and friction"
    },

    "historical_significance": {
        "galileo": {
            "discovery": "Galileo discovered that pendulum period is independent of amplitude for small angles",
            "experiment": "Observed swinging chandeliers in Pisa Cathedral",
            "year": 1583
        },
        "huygens": {
            "invention": "Invented the pendulum clock in 1656",
            "improvement": "Used pendulum to regulate timekeeping accuracy",
            "impact": "Revolutionized navigation and scientific time measurement"
        },
        "foucault": {
            "pendulum": "Demonstrated Earth's rotation with a long pendulum in 1851",
            "location": "Paris Observatory",
            "significance": "First laboratory demonstration of Earth's rotation"
        }
    },

    "applications": {
        "clocks": "Regulate time in pendulum clocks",
        "seismometers": "Detect earthquakes through pendulum motion",
        "gravimetry": "Measure local gravitational field",
        "physics_education": "Demonstrate harmonic motion and energy conservation",
        "engineering": "Design vibration dampers and shock absorbers"
    },

    "simulation_parameters": {
        "default_length": 200,  # pixels
        "default_angle": 60,    # degrees
        "default_gravity": 9.81,  # m/s^2
        "default_damping": 0.995,  # energy loss per frame
        "time_step": 0.016,     # ~60 FPS
        "trail_length": 200,    # number of trail points
        "scale_factor": 100     # pixels per meter
    }
}


# Educational scenarios
PENDULUM_SCENARIOS = {
    "harmonic_oscillator": {
        "description": "Demonstrates simple harmonic motion for small angles",
        "setup": {"length": 200, "angle": 15, "damping": 1.0},
        "learning_points": [
            "Period is independent of amplitude for small angles",
            "Motion follows sine wave pattern",
            "Energy oscillates between potential and kinetic"
        ]
    },

    "large_angle_effects": {
        "description": "Shows how large angles deviate from simple harmonic motion",
        "setup": {"length": 200, "angle": 120, "damping": 1.0},
        "learning_points": [
            "Period increases with amplitude",
            "Motion is no longer sinusoidal",
            "Energy conservation still holds"
        ]
    },

    "damped_oscillation": {
        "description": "Demonstrates energy loss and damping effects",
        "setup": {"length": 200, "angle": 60, "damping": 0.98},
        "learning_points": [
            "Amplitude decreases exponentially",
            "Energy is lost over time",
            "Motion eventually stops"
        ]
    },

    "double_pendulum_chaos": {
        "description": "Shows chaotic behavior of double pendulum",
        "setup": {"type": "double", "length1": 200, "length2": 150, "angle1": 60, "angle2": 45},
        "learning_points": [
            "Small changes in initial conditions lead to very different outcomes",
            "Motion appears random despite deterministic equations",
            "Sensitive dependence on initial conditions"
        ]
    },

    "variable_gravity": {
        "description": "Shows how gravity affects pendulum period",
        "setup": {"length": 200, "angle": 30, "gravity": 3.7},  # Moon gravity
        "learning_points": [
            "Period increases as gravity decreases",
            "T proportional to 1/sqrt(g) relationship",
            "Same pendulum would swing slower on Moon"
        ]
    }
}


# Physics equations and derivations
PENDULUM_EQUATIONS = {
    "simple_pendulum_derivation": {
        "force_analysis": "Net torque tau = -mgL sin(theta) = I alpha",
        "momentum_equation": "tau = I d^2theta/dt^2 => -mgL sin(theta) = mL^2 d^2theta/dt^2",
        "final_equation": "d^2theta/dt^2 + (g/L)sin(theta) = 0",
        "small_angle": "sin(theta) ≈ theta => d^2theta/dt^2 + (g/L)theta = 0"
    },

    "period_calculations": {
        "exact_period": "T = 4*sqrt(L/g) * integral(dtheta/sqrt(2(cos(theta) - cos(theta0)))) from 0 to theta0",
        "approximation": "T ≈ 2*pi*sqrt(L/g) (1 + theta0^2/16 + ...)",
        "relative_error": "Error ≈ (theta0^2/16) for theta0 in radians"
    },

    "double_pendulum_lagrangian": {
        "kinetic_energy": "T = 1/2*m1*L1^2*dtheta1/dt^2 + 1/2*m2[L1^2*dtheta1/dt^2 + L2^2*dtheta2/dt^2 + 2*L1*L2*dtheta1/dt*dtheta2/dt*cos(theta1-theta2)]",
        "potential_energy": "V = -m1*g*L1*cos(theta1) - m2*g(L1*cos(theta1) + L2*cos(theta2))",
        "lagrangian": "L = T - V",
        "equations": "d/dt(dL/d(dtheta/dt)) - dL/dtheta = 0"
    }
}


def get_pendulum_info(pendulum_type="simple"):
    """Get information about a specific type of pendulum."""
    return PENDULUM_DATA.get(pendulum_type, {})


def get_scenario_info(scenario_name):
    """Get information about a specific educational scenario."""
    return PENDULUM_SCENARIOS.get(scenario_name, {})


def calculate_period(length, gravity=9.81, angle_degrees=None):
    """Calculate pendulum period using different approximations."""
    length_m = length / 100.0  # Convert pixels to meters

    # Exact small angle approximation
    small_angle_period = 2 * math.pi * math.sqrt(length_m / gravity)

    if angle_degrees is None:
        return small_angle_period

    # Large angle correction (first order)
    angle_rad = math.radians(angle_degrees)
    correction = angle_rad**2 / 16
    large_angle_period = small_angle_period * (1 + correction)

    return {
        "small_angle": small_angle_period,
        "large_angle_approx": large_angle_period,
        "relative_error": correction
    }


def calculate_energy(length, angle_radians, angular_velocity, gravity=9.81):
    """Calculate potential and kinetic energy of pendulum."""
    length_m = length / 100.0  # Convert to meters

    # Potential energy (relative to bottom position)
    potential = gravity * length_m * (1 - math.cos(angle_radians))

    # Kinetic energy
    kinetic = 0.5 * length_m**2 * angular_velocity**2

    return {
        "potential": potential,
        "kinetic": kinetic,
        "total": potential + kinetic
    }


def get_historical_context():
    """Get historical information about pendulums."""
    return PENDULUM_DATA["historical_significance"]


def get_applications():
    """Get practical applications of pendulums."""
    return PENDULUM_DATA["applications"]


def validate_parameters(length, angle_degrees, gravity, damping):
    """Validate simulation parameters."""
    errors = []

    if not (10 <= length <= 500):
        errors.append(f"Length must be between 10 and 500 pixels (got {length})")

    if not (-180 <= angle_degrees <= 180):
        errors.append(f"Angle must be between -180 and 180 degrees (got {angle_degrees})")

    if not (0.1 <= gravity <= 50):
        errors.append(f"Gravity must be between 0.1 and 50 m/s^2 (got {gravity})")

    if not (0.8 <= damping <= 1.0):
        errors.append(f"Damping must be between 0.8 and 1.0 (got {damping})")

    return errors


# Constants for different celestial bodies
GRAVITY_CONSTANTS = {
    "Earth": 9.81,
    "Moon": 1.62,
    "Mars": 3.71,
    "Venus": 8.87,
    "Jupiter": 24.79,
    "Saturn": 10.44,
    "Uranus": 8.69,
    "Neptune": 11.15,
    "Pluto": 0.62,
    "Sun": 274.0,
    "Mercury": 3.7,
    "Zero Gravity": 0.0
}


def get_gravity_constant(body_name):
    """Get gravitational acceleration for different celestial bodies."""
    return GRAVITY_CONSTANTS.get(body_name, 9.81)