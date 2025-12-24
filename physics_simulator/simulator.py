"""Core simulator for physics engine concepts, focusing on game development physics.

This module demonstrates the complexity of real-time physics simulation in games,
covering numerical integration, collision detection, and constraint solving.
"""

import math
from .data import (
    PHYSICS_FUNDAMENTALS, INTEGRATION_METHODS, GRAVITY_CONCEPTS,
    COLLISION_DETECTION, PENDULUM_PHYSICS, RIGID_BODY_DYNAMICS,
    CONSTRAINTS_AND_JOINTS, PHYSICS_ENGINE_CHALLENGES, GAME_PHYSICS_SIMULATIONS,
    CALCULUS_IN_PHYSICS
)


class PhysicsSimulator:
    """Simulator for physics engine concepts and game development physics."""

    def __init__(self):
        """Initialize the physics simulator with fundamental constants."""
        self.G = 6.67430e-11  # Gravitational constant
        self.g = 9.81  # Standard gravity
        self.dt = 0.016  # Typical game timestep (60 FPS)

        # Physics objects for simulation
        self.objects = []
        self.constraints = []

    def explain_newtons_law(self, law_number):
        """Explain one of Newton's laws."""
        law_names = {
            1: "Newton's First Law",
            2: "Newton's Second Law",
            3: "Newton's Third Law"
        }
        law_name = law_names.get(law_number)
        if not law_name or law_name not in PHYSICS_FUNDAMENTALS:
            raise ValueError(f"Law number {law_number} not found. Must be 1, 2, or 3.")
        return PHYSICS_FUNDAMENTALS[law_name]

    def demonstrate_integration_method(self, method_name):
        """Demonstrate a numerical integration method."""
        if method_name not in INTEGRATION_METHODS:
            raise ValueError(f"Integration method '{method_name}' not found.")
        return INTEGRATION_METHODS[method_name]

    def simulate_euler_integration(self, initial_pos=0, initial_vel=0, force=10, mass=1, steps=10):
        """Simulate simple Euler integration for a particle under constant force."""
        positions = [initial_pos]
        velocities = [initial_vel]
        times = [0]

        pos, vel, t = initial_pos, initial_vel, 0

        for i in range(steps):
            # F = ma → a = F/m
            accel = force / mass

            # Euler integration
            vel_new = vel + accel * self.dt
            pos_new = pos + vel * self.dt
            t_new = t + self.dt

            positions.append(pos_new)
            velocities.append(vel_new)
            times.append(t_new)

            pos, vel, t = pos_new, vel_new, t_new

        return {
            "description": "Euler integration of F=ma for constant force",
            "parameters": f"Initial pos={initial_pos}, vel={initial_vel}, F={force}N, m={mass}kg",
            "timestep": self.dt,
            "positions": positions,
            "velocities": velocities,
            "times": times,
            "final_position": positions[-1],
            "final_velocity": velocities[-1],
            "analytical_final_pos": initial_pos + initial_vel * t + 0.5 * accel * t**2
        }

    def simulate_projectile_motion(self, initial_vel=20, angle_deg=45, height=0):
        """Simulate projectile motion with gravity."""
        angle_rad = math.radians(angle_deg)
        v0x = initial_vel * math.cos(angle_rad)
        v0y = initial_vel * math.sin(angle_rad)

        # Analytical solution
        time_of_flight = (v0y + math.sqrt(v0y**2 + 2 * self.g * height)) / self.g
        max_height = height + (v0y**2) / (2 * self.g)
        range_distance = v0x * time_of_flight

        # Numerical simulation
        positions_x = [0]
        positions_y = [height]
        times = [0]

        x, y, t = 0, height, 0
        vx, vy = v0x, v0y

        while y >= 0 and t < 10:  # Safety limit
            # Euler integration
            vx_new = vx  # No horizontal acceleration
            vy_new = vy - self.g * self.dt
            x_new = x + vx * self.dt
            y_new = y + vy * self.dt
            t_new = t + self.dt

            positions_x.append(x_new)
            positions_y.append(y_new)
            times.append(t_new)

            x, y, vx, vy, t = x_new, y_new, vx_new, vy_new, t_new

        return {
            "description": f"Projectile motion at {angle_deg}° with initial speed {initial_vel} m/s",
            "analytical": {
                "time_of_flight": time_of_flight,
                "max_height": max_height,
                "range": range_distance
            },
            "numerical": {
                "positions_x": positions_x,
                "positions_y": positions_y,
                "times": times,
                "final_x": positions_x[-1],
                "max_y_numerical": max(positions_y)
            },
            "error_analysis": {
                "range_error": abs(positions_x[-1] - range_distance),
                "height_error": abs(max(positions_y) - max_height)
            }
        }

    def simulate_pendulum(self, length=1.0, initial_angle_deg=30, damping=0.0, steps=100):
        """Simulate pendulum motion using numerical integration."""
        angle_rad = math.radians(initial_angle_deg)
        angular_vel = 0

        angles = [angle_rad]
        angular_velocities = [angular_vel]
        times = [0]

        angle, omega, t = angle_rad, angular_vel, 0

        for i in range(steps):
            # Pendulum equation: d²θ/dt² = -(g/L)sinθ - b*dθ/dt
            alpha = -(self.g / length) * math.sin(angle) - damping * omega

            # Semi-implicit Euler integration
            omega_new = omega + alpha * self.dt
            angle_new = angle + omega_new * self.dt
            t_new = t + self.dt

            angles.append(angle_new)
            angular_velocities.append(omega_new)
            times.append(t_new)

            angle, omega, t = angle_new, omega_new, t_new

        # Calculate period (approximate)
        zero_crossings = []
        for i in range(1, len(angles)):
            if angles[i-1] * angles[i] < 0:  # Sign change
                zero_crossings.append(times[i])

        period = None
        if len(zero_crossings) >= 2:
            period = 2 * (zero_crossings[1] - zero_crossings[0])

        return {
            "description": f"Pendulum simulation: L={length}m, θ₀={initial_angle_deg}°, damping={damping}",
            "parameters": {
                "length": length,
                "initial_angle": initial_angle_deg,
                "damping_coefficient": damping,
                "timestep": self.dt
            },
            "analytical_period": 2 * math.pi * math.sqrt(length / self.g),
            "numerical_period": period,
            "data": {
                "angles_deg": [math.degrees(a) for a in angles],
                "angular_velocities": angular_velocities,
                "times": times
            },
            "energy_conservation": self._calculate_pendulum_energy(angles, angular_velocities, length)
        }

    def _calculate_pendulum_energy(self, angles, angular_velocities, length):
        """Calculate total energy for pendulum (should be conserved without damping)."""
        energies = []
        for angle, omega in zip(angles, angular_velocities):
            # Potential energy: mgh = mgL(1 - cosθ)
            # Kinetic energy: 0.5 * I * ω² = 0.5 * (mL²) * ω²
            # Total E = mgL(1 - cosθ) + 0.5 mL² ω²
            potential = self.g * length * (1 - math.cos(angle))
            kinetic = 0.5 * length**2 * omega**2
            total = potential + kinetic
            energies.append(total)

        return {
            "energies": energies,
            "initial_energy": energies[0],
            "final_energy": energies[-1],
            "energy_loss": energies[0] - energies[-1],
            "relative_error": abs(energies[-1] - energies[0]) / energies[0] if energies[0] != 0 else 0
        }

    def simulate_collision_response(self, m1=1, v1=5, m2=1, v2=-3, e=0.8):
        """Simulate 1D elastic collision between two objects."""
        # Conservation of momentum: m1*v1 + m2*v2 = m1*v1' + m2*v2'
        # Coefficient of restitution: e = -(v1' - v2') / (v1 - v2)

        relative_vel = v1 - v2

        # Final velocities after collision
        v1_final = v1 - (2 * m2 / (m1 + m2)) * relative_vel * e
        v2_final = v2 + (2 * m1 / (m1 + m2)) * relative_vel * e

        # Kinetic energy before and after
        ke_before = 0.5 * m1 * v1**2 + 0.5 * m2 * v2**2
        ke_after = 0.5 * m1 * v1_final**2 + 0.5 * m2 * v2_final**2

        return {
            "description": f"1D collision: m1={m1}kg@{v1}m/s, m2={m2}kg@{v2}m/s, e={e}",
            "initial_state": {"v1": v1, "v2": v2, "ke_total": ke_before},
            "final_state": {"v1_final": v1_final, "v2_final": v2_final, "ke_total": ke_after},
            "momentum_conserved": abs(m1*v1 + m2*v2 - (m1*v1_final + m2*v2_final)) < 1e-10,
            "energy_analysis": {
                "ke_before": ke_before,
                "ke_after": ke_after,
                "energy_loss": ke_before - ke_after,
                "energy_efficiency": ke_after / ke_before if ke_before > 0 else 0
            },
            "collision_type": "elastic" if abs(ke_before - ke_after) < 0.01 else "inelastic"
        }

    def demonstrate_integration_stability(self, omega=10, method="euler", steps=100):
        """Demonstrate stability issues with different integration methods for harmonic oscillator."""
        # Equation: d²x/dt² = -ω²x (simple harmonic motion)
        # Analytical solution: x(t) = A*cos(ωt + φ)

        # Initial conditions
        x, v = 1.0, 0.0  # Start at maximum displacement
        positions = [x]
        velocities = [v]
        times = [0]
        energies = [0.5 * omega**2 * x**2 + 0.5 * v**2]  # Total energy: 0.5*k*x² + 0.5*m*v²

        t = 0
        for i in range(steps):
            if method == "euler":
                # Explicit Euler: unstable for large ω*dt
                a = -omega**2 * x
                v_new = v + a * self.dt
                x_new = x + v * self.dt
            elif method == "semi_implicit":
                # Semi-implicit Euler: more stable
                a = -omega**2 * x
                v_new = v + a * self.dt
                x_new = x + v_new * self.dt
            elif method == "verlet":
                # Verlet integration: symplectic
                if i == 0:
                    # First step using semi-implicit
                    a = -omega**2 * x
                    v_new = v + a * self.dt
                    x_new = x + v_new * self.dt
                else:
                    a = -omega**2 * x
                    x_new = 2*x - positions[-2] + a * self.dt**2
                    v_new = (x_new - x) / self.dt

            t += self.dt

            # Calculate energy
            energy = 0.5 * omega**2 * x_new**2 + 0.5 * v_new**2

            positions.append(x_new)
            velocities.append(v_new)
            times.append(t)
            energies.append(energy)

            x, v = x_new, v_new

        # Analytical solution for comparison
        analytical_positions = [math.cos(omega * t) for t in times]

        return {
            "description": f"Harmonic oscillator stability test: ω={omega} rad/s, dt={self.dt}, method={method}",
            "stability_criterion": {
                "euler_limit": 2/omega,
                "current_dt": self.dt,
                "is_stable": self.dt < 2/omega if method == "euler" else True
            },
            "data": {
                "positions": positions,
                "velocities": velocities,
                "times": times,
                "energies": energies,
                "analytical_positions": analytical_positions
            },
            "error_analysis": {
                "final_position_error": abs(positions[-1] - analytical_positions[-1]),
                "max_position_error": max(abs(p - a) for p, a in zip(positions, analytical_positions)),
                "energy_drift": abs(energies[-1] - energies[0])
            },
            "stability_assessment": self._assess_stability(positions, energies)
        }

    def _assess_stability(self, positions, energies):
        """Assess numerical stability of the simulation."""
        # Check for explosion (positions becoming very large)
        max_pos = max(abs(p) for p in positions)
        exploded = max_pos > 1000

        # Check energy conservation
        initial_energy = energies[0]
        final_energy = energies[-1]
        energy_drift = abs(final_energy - initial_energy)
        energy_conserved = energy_drift < 0.1 * initial_energy

        # Check for oscillation decay/amplification
        peak_positions = []
        for i in range(1, len(positions)-1):
            if abs(positions[i]) > abs(positions[i-1]) and abs(positions[i]) > abs(positions[i+1]):
                peak_positions.append(abs(positions[i]))

        amplitude_trend = "stable"
        if len(peak_positions) > 3:
            if peak_positions[-1] > peak_positions[0] * 1.1:
                amplitude_trend = "amplifying"
            elif peak_positions[-1] < peak_positions[0] * 0.9:
                amplitude_trend = "damping"

        return {
            "exploded": exploded,
            "energy_conserved": energy_conserved,
            "amplitude_trend": amplitude_trend,
            "overall_stability": "stable" if not exploded and energy_conserved else "unstable"
        }

    def explain_physics_engine_complexity(self):
        """Explain why physics engines are complex in game development."""
        return {
            "numerical_integration": "Must handle stability, accuracy, and performance trade-offs",
            "constraint_solving": "Iterative methods for joints, contacts, and collisions",
            "broad_vs_narrow_phase": "Multi-stage collision detection for performance",
            "tuning_difficulty": "No universal parameters - depends on game scale and feel",
            "real_time_constraints": "Must run at 60+ FPS with low latency",
            "scale_problems": "Different physics for ragdolls vs orbital mechanics",
            "multithreading": "Parallel constraint solving and collision detection",
            "memory_management": "Efficient data structures for many objects",
            "floating_point_precision": "Numerical errors accumulate over time",
            "warm_starting": "Using previous frame's solution to improve convergence"
        }

    def demonstrate_constraint_solver(self, iterations=10):
        """Demonstrate iterative constraint solving for a simple system."""
        # Simple distance constraint between two particles
        # Particle 1: fixed at (0, 0)
        # Particle 2: free, connected by spring

        p1 = [0, 0]  # Fixed
        p2 = [2, 1]  # Initial position
        rest_length = 1.5
        stiffness = 0.5

        positions_over_time = [p2.copy()]

        for iteration in range(iterations):
            # Calculate constraint violation
            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            current_length = math.sqrt(dx*dx + dy*dy)
            violation = current_length - rest_length

            # Constraint gradient (direction to move p2)
            if current_length > 0:
                grad_x = dx / current_length
                grad_y = dy / current_length
            else:
                grad_x, grad_y = 1, 0  # Fallback

            # Apply correction (only to p2 since p1 is fixed)
            correction = -stiffness * violation
            p2[0] += correction * grad_x
            p2[1] += correction * grad_y

            positions_over_time.append(p2.copy())

        final_length = math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2)

        return {
            "description": f"Distance constraint solver: rest_length={rest_length}, stiffness={stiffness}",
            "initial_state": {"p1": [0,0], "p2": [2,1], "initial_distance": math.sqrt(5)},
            "final_state": {"p1": p1, "p2": p2, "final_distance": final_length},
            "constraint_satisfaction": abs(final_length - rest_length),
            "iterations": iterations,
            "position_history": positions_over_time
        }

    def analyze_performance_bottlenecks(self):
        """Analyze common performance bottlenecks in physics engines."""
        return {
            "broad_phase_collision": {
                "complexity": "O(n log n) to O(n²)",
                "solutions": "Spatial hashing, BVH, sweep and prune",
                "game_impact": "Critical for 1000+ objects"
            },
            "constraint_solver": {
                "complexity": "O(iterations × constraints)",
                "solutions": "Parallel solving, warm starting, reduced iterations",
                "game_impact": "Jointed objects, ragdolls, stacks"
            },
            "narrow_phase_collision": {
                "complexity": "O(contacts × vertices)",
                "solutions": "Simplified collision shapes, early outs",
                "game_impact": "Complex meshes, terrain collision"
            },
            "integration": {
                "complexity": "O(objects)",
                "solutions": "SIMD, parallel processing",
                "game_impact": "Many moving objects"
            }
        }
