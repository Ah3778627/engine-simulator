"""
Text-based Pendulum Simulator
Demonstrates pendulum physics calculations without graphical interface.
Shows the complexity of physics simulation in games.
"""

import math
import time
import os
from enum import Enum


class PendulumType(Enum):
    SIMPLE = "simple"
    DOUBLE = "double"


class TextBasedPendulumSimulator:
    """Text-based pendulum simulator for physics demonstration."""

    def __init__(self):
        # Physics constants
        self.gravity = 9.81
        self.damping = 0.995  # Energy loss per frame

        # Pendulum parameters
        self.pendulum_type = PendulumType.SIMPLE
        self.length1 = 200  # pixels (simulated)
        self.length2 = 150  # pixels (for double pendulum)
        self.angle1 = math.pi / 3  # Initial angle (60 degrees)
        self.angle2 = math.pi / 4  # Initial angle for second pendulum
        self.angular_vel1 = 0
        self.angular_vel2 = 0

        # Simulation settings
        self.time_step = 0.016  # ~60 FPS
        self.paused = False

        # Data collection for analysis
        self.time_data = []
        self.angle1_data = []
        self.angle2_data = []
        self.energy_data = []

        # Console display settings
        self.display_width = 80
        self.display_height = 20
        self.pivot_x = self.display_width // 2
        self.pivot_y = 2

    def run(self):
        """Main simulation loop."""
        print("Text-Based Pendulum Simulator")
        print("=" * 40)
        print("Controls: 'p' to pause/resume, 'r' to reset, 'q' to quit")
        print("Type: '1' for simple, '2' for double pendulum")
        print()

        running = True
        while running:
            self.display_pendulum()
            self.display_info()

            # Handle input
            if self.is_key_pressed():
                key = self.get_key()
                if key == 'q':
                    running = False
                elif key == 'p':
                    self.paused = not self.paused
                elif key == 'r':
                    self.reset_pendulum()
                elif key == '1':
                    self.pendulum_type = PendulumType.SIMPLE
                    self.reset_pendulum()
                elif key == '2':
                    self.pendulum_type = PendulumType.DOUBLE
                    self.reset_pendulum()

            # Update physics if not paused
            if not self.paused:
                self.update_physics()

            time.sleep(self.time_step)

        print("\nSimulation ended.")

    def is_key_pressed(self):
        """Check if a key is pressed (non-blocking)."""
        try:
            import msvcrt
            return msvcrt.kbhit()
        except ImportError:
            # For non-Windows systems
            return False

    def get_key(self):
        """Get the pressed key."""
        try:
            import msvcrt
            return msvcrt.getch().decode('utf-8').lower()
        except ImportError:
            return ''

    def reset_pendulum(self):
        """Reset pendulum to initial conditions."""
        self.angle1 = math.pi / 3
        self.angle2 = math.pi / 4
        self.angular_vel1 = 0
        self.angular_vel2 = 0
        self.time_data = []
        self.angle1_data = []
        self.angle2_data = []
        self.energy_data = []

    def update_physics(self):
        """Update pendulum physics using numerical integration."""
        if self.pendulum_type == PendulumType.SIMPLE:
            self.update_simple_pendulum()
        else:
            self.update_double_pendulum()

        # Store data for analysis
        self.time_data.append(len(self.time_data) * self.time_step)
        self.angle1_data.append(math.degrees(self.angle1))
        if self.pendulum_type == PendulumType.DOUBLE:
            self.angle2_data.append(math.degrees(self.angle2))

        # Calculate energy
        if self.pendulum_type == PendulumType.SIMPLE:
            potential = self.gravity * (self.length1 / 100) * (1 - math.cos(self.angle1))
            kinetic = 0.5 * (self.length1 / 100)**2 * self.angular_vel1**2
        else:
            potential = self.gravity * ((self.length1 / 100) * (1 - math.cos(self.angle1)) +
                                      (self.length2 / 100) * (1 - math.cos(self.angle2)))
            kinetic = 0.5 * ((self.length1 / 100)**2 * self.angular_vel1**2 +
                            (self.length2 / 100)**2 * self.angular_vel2**2)

        self.energy_data.append(potential + kinetic)

    def update_simple_pendulum(self):
        """Update simple pendulum physics."""
        # Pendulum equation: d^2theta/dt^2 = -(g/L)sin(theta) - damping*dtheta/dt
        accel = -(self.gravity / (self.length1 / 100)) * math.sin(self.angle1) - 0.01 * self.angular_vel1

        # Semi-implicit Euler integration
        self.angular_vel1 += accel * self.time_step
        self.angle1 += self.angular_vel1 * self.time_step

        # Apply damping
        self.angular_vel1 *= self.damping

    def update_double_pendulum(self):
        """Update double pendulum physics using Lagrangian mechanics."""
        # Convert lengths to meters (divide by 100 for scaling)
        L1 = self.length1 / 100
        L2 = self.length2 / 100
        m1 = m2 = 1.0  # masses

        # Angular accelerations (derived from Lagrangian)
        denom1 = 2 * m1 + m2 - m2 * math.cos(2 * self.angle1 - 2 * self.angle2)
        denom2 = (L2 / L1) * denom1

        a1 = (self.gravity * (math.sin(self.angle2) * math.cos(self.angle1 - self.angle2) - math.sin(self.angle1) * (m2 / (m1 + m2))) -
              (L2 / L1) * self.angular_vel2**2 * math.sin(self.angle1 - self.angle2) -
              self.angular_vel1**2 * math.sin(self.angle1 - self.angle2) * math.cos(self.angle1 - self.angle2)) / denom2

        a2 = (self.gravity * (m1 + m2) * (math.sin(self.angle1) * math.cos(self.angle1 - self.angle2) - math.sin(self.angle2)) +
              (m1 + m2) * L1 * self.angular_vel1**2 * math.sin(self.angle1 - self.angle2) * math.cos(self.angle1 - self.angle2) +
              m2 * L2 * self.angular_vel2**2 * math.sin(self.angle1 - self.angle2)) / (L2 * denom1)

        # Semi-implicit Euler integration
        self.angular_vel1 += a1 * self.time_step
        self.angular_vel2 += a2 * self.time_step
        self.angle1 += self.angular_vel1 * self.time_step
        self.angle2 += self.angular_vel2 * self.time_step

        # Apply damping
        self.angular_vel1 *= self.damping
        self.angular_vel2 *= self.damping

    def display_pendulum(self):
        """Display the pendulum in text form."""
        # Clear screen (Windows)
        os.system('cls' if os.name == 'nt' else 'clear')

        # Create display grid
        grid = [[' ' for _ in range(self.display_width)] for _ in range(self.display_height)]

        # Draw pivot
        grid[self.pivot_y][self.pivot_x] = 'O'

        if self.pendulum_type == PendulumType.SIMPLE:
            self.draw_simple_pendulum_text(grid)
        else:
            self.draw_double_pendulum_text(grid)

        # Print grid
        for row in grid:
            print(''.join(row))

    def draw_simple_pendulum_text(self, grid):
        """Draw simple pendulum in text grid."""
        # Calculate bob position
        bob_x = int(self.pivot_x + 15 * math.sin(self.angle1))  # Scaled for display
        bob_y = int(self.pivot_y + 8 * math.cos(self.angle1))

        # Draw rod
        steps = max(abs(bob_x - self.pivot_x), abs(bob_y - self.pivot_y))
        if steps > 0:
            for i in range(steps + 1):
                x = int(self.pivot_x + i * (bob_x - self.pivot_x) / steps)
                y = int(self.pivot_y + i * (bob_y - self.pivot_y) / steps)
                if 0 <= x < self.display_width and 0 <= y < self.display_height:
                    grid[y][x] = '-'

        # Draw bob
        if 0 <= bob_x < self.display_width and 0 <= bob_y < self.display_height:
            grid[bob_y][bob_x] = 'O'

    def draw_double_pendulum_text(self, grid):
        """Draw double pendulum in text grid."""
        # Calculate positions
        x1 = int(self.pivot_x + 12 * math.sin(self.angle1))
        y1 = int(self.pivot_y + 6 * math.cos(self.angle1))
        x2 = int(x1 + 10 * math.sin(self.angle2))
        y2 = int(y1 + 5 * math.cos(self.angle2))

        # Draw first rod
        steps1 = max(abs(x1 - self.pivot_x), abs(y1 - self.pivot_y))
        if steps1 > 0:
            for i in range(steps1 + 1):
                x = int(self.pivot_x + i * (x1 - self.pivot_x) / steps1)
                y = int(self.pivot_y + i * (y1 - self.pivot_y) / steps1)
                if 0 <= x < self.display_width and 0 <= y < self.display_height:
                    grid[y][x] = '-'

        # Draw second rod
        steps2 = max(abs(x2 - x1), abs(y2 - y1))
        if steps2 > 0:
            for i in range(steps2 + 1):
                x = int(x1 + i * (x2 - x1) / steps2)
                y = int(y1 + i * (y2 - y1) / steps2)
                if 0 <= x < self.display_width and 0 <= y < self.display_height:
                    grid[y][x] = '-'

        # Draw bobs
        if 0 <= x1 < self.display_width and 0 <= y1 < self.display_height:
            grid[y1][x1] = 'O'
        if 0 <= x2 < self.display_width and 0 <= y2 < self.display_height:
            grid[y2][x2] = 'o'

    def display_info(self):
        """Display simulation information."""
        print(f"\nPendulum Type: {self.pendulum_type.value.upper()}")
        print(f"Status: {'PAUSED' if self.paused else 'RUNNING'}")
        print(f"Angle 1: {math.degrees(self.angle1):.1f} deg")
        if self.pendulum_type == PendulumType.DOUBLE:
            print(f"Angle 2: {math.degrees(self.angle2):.1f} deg")
        print(f"Gravity: {self.gravity} m/s^2")
        print(f"Damping: {self.damping}")

        if self.energy_data:
            current_energy = self.energy_data[-1]
            initial_energy = self.energy_data[0] if self.energy_data else current_energy
            energy_loss = initial_energy - current_energy
            print(f"Total Energy: {current_energy:.3f} J")
            print(f"Energy Loss: {energy_loss:.3f} J")

        print("\nControls: p=pause, r=reset, 1=simple, 2=double, q=quit")


def main():
    """Main function to run the text-based pendulum simulator."""
    simulator = TextBasedPendulumSimulator()
    simulator.run()


if __name__ == "__main__":
    main()