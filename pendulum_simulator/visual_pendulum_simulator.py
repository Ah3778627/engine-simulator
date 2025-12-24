"""
Visual Pendulum Simulator using Matplotlib
Demonstrates real-time pendulum physics with beautiful animations
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Circle
import math
import time


class VisualPendulumSimulator:
    """Visual pendulum simulator using matplotlib animations."""

    def __init__(self, pendulum_type="simple", length1=200, length2=150,
                 angle1=60, angle2=45, gravity=9.81, damping=0.999, performance_mode=False):
        """
        Initialize the visual pendulum simulator.

        Args:
            pendulum_type: "simple" or "double"
            length1: Length of first pendulum (pixels)
            length2: Length of second pendulum (pixels)
            angle1: Initial angle of first pendulum (degrees)
            angle2: Initial angle of second pendulum (degrees)
            gravity: Gravity acceleration (m/s²)
            damping: Damping factor (0.9-1.0)
        """
        self.pendulum_type = pendulum_type
        self.length1 = length1 / 100  # Convert to meters for physics
        self.length2 = length2 / 100
        self.angle1 = math.radians(angle1)
        self.angle2 = math.radians(angle2)
        self.gravity = gravity
        self.damping = damping
        self.performance_mode = performance_mode

        # Performance settings
        if performance_mode:
            self.max_trail_length = 50  # Even shorter trail
            self.energy_update_interval = 10  # Update energy less frequently
            self.animation_interval = 50  # ~20 FPS for performance mode
        else:
            self.max_trail_length = 100
            self.energy_update_interval = 5
            self.animation_interval = 33  # ~30 FPS for normal mode

        # Physics state
        self.angular_vel1 = 0.0
        self.angular_vel2 = 0.0
        self.time_step = 0.016  # ~60 FPS

        # Energy tracking
        self.initial_energy = self.calculate_total_energy()
        self.current_energy = self.initial_energy

        # Animation setup
        self.fig, self.ax = plt.subplots(figsize=(10, 8))
        self.setup_plot()

        # Performance settings
        self.frame_count = 0

        # Trail data
        self.trail_x = []
        self.trail_y = []
        self.max_trail_length = 100  # Reduced from 200 for better performance

        # Animation control
        self.paused = False
        self.show_trail = True
        self.show_energy = True

    def setup_plot(self):
        """Set up the matplotlib plot."""
        self.ax.set_xlim(-3, 3)
        self.ax.set_ylim(-3, 3)
        self.ax.set_aspect('equal')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title('Interactive Pendulum Simulator', fontsize=16, pad=20)

        # Create pendulum elements
        self.pivot = Circle((0, 0), 0.05, color='black', zorder=10)
        self.ax.add_patch(self.pivot)

        # First pendulum
        self.line1, = self.ax.plot([], [], 'b-', linewidth=3, zorder=5)
        self.bob1 = Circle((0, 0), 0.08, color='blue', zorder=10)
        self.ax.add_patch(self.bob1)

        # Second pendulum (for double)
        if self.pendulum_type == "double":
            self.line2, = self.ax.plot([], [], 'r-', linewidth=3, zorder=5)
            self.bob2 = Circle((0, 0), 0.08, color='red', zorder=10)
            self.ax.add_patch(self.bob2)

        # Trail
        self.trail_line, = self.ax.plot([], [], 'g-', alpha=0.5, linewidth=1, zorder=1)

        # Energy plot
        self.energy_ax = self.fig.add_axes([0.7, 0.15, 0.25, 0.2])
        self.energy_ax.set_title('Energy Conservation', fontsize=10)
        self.energy_ax.set_xlabel('Time (s)', fontsize=8)
        self.energy_ax.set_ylabel('Energy (J)', fontsize=8)
        self.energy_line, = self.energy_ax.plot([], [], 'purple', linewidth=2)
        self.energy_ax.grid(True, alpha=0.3)

        # Info text
        self.info_text = self.ax.text(-2.8, 2.8, '', fontsize=10, verticalalignment='top',
                                    bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

        # Controls text
        controls = """Controls:
Space: Pause/Resume
R: Reset
T: Toggle trail
E: Toggle energy plot
Q: Quit"""
        self.ax.text(-2.8, -2.8, controls, fontsize=9, verticalalignment='bottom',
                    bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))

    def calculate_positions(self):
        """Calculate current positions of pendulum bobs."""
        # First bob position
        x1 = self.length1 * math.sin(self.angle1)
        y1 = -self.length1 * math.cos(self.angle1)

        positions = {'x1': x1, 'y1': y1}

        if self.pendulum_type == "double":
            # Second bob position (relative to first bob)
            x2 = x1 + self.length2 * math.sin(self.angle2)
            y2 = y1 - self.length2 * math.cos(self.angle2)
            positions.update({'x2': x2, 'y2': y2})

        return positions

    def update_simple_pendulum(self):
        """Update simple pendulum physics."""
        # Pendulum equation: d^2theta/dt^2 = -(g/L)sin(theta) - damping*dtheta/dt
        accel = -(self.gravity / self.length1) * math.sin(self.angle1) - 0.01 * self.angular_vel1

        # Semi-implicit Euler integration
        self.angular_vel1 += accel * self.time_step
        self.angle1 += self.angular_vel1 * self.time_step

        # Apply damping
        self.angular_vel1 *= self.damping

    def update_double_pendulum(self):
        """Update double pendulum physics using Lagrangian mechanics."""
        # Calculate accelerations using Lagrangian equations
        cos_diff = math.cos(self.angle1 - self.angle2)
        sin_diff = math.sin(self.angle1 - self.angle2)

        # Denominators for the equations
        denom1 = 2 * self.length1 - self.length1 * cos_diff * cos_diff
        denom2 = (self.length2 / self.length1) * denom1

        # Angular accelerations
        accel1 = (self.gravity * (math.sin(self.angle2) * cos_diff - math.sin(self.angle1)) -
                 (self.length2 * self.angular_vel2 * self.angular_vel2 +
                  self.length1 * self.angular_vel1 * self.angular_vel1 * cos_diff) * sin_diff) / denom1

        accel2 = (self.gravity * (math.sin(self.angle1) * cos_diff - math.sin(self.angle2)) +
                 (self.length1 * self.angular_vel1 * self.angular_vel1 +
                  self.length2 * self.angular_vel2 * self.angular_vel2 * cos_diff) * sin_diff) / denom2

        # Apply damping
        accel1 -= 0.01 * self.angular_vel1
        accel2 -= 0.01 * self.angular_vel2

        # Semi-implicit Euler integration
        self.angular_vel1 += accel1 * self.time_step
        self.angular_vel2 += accel2 * self.time_step
        self.angle1 += self.angular_vel1 * self.time_step
        self.angle2 += self.angular_vel2 * self.time_step

        # Apply damping
        self.angular_vel1 *= self.damping
        self.angular_vel2 *= self.damping

    def calculate_total_energy(self):
        """Calculate total mechanical energy of the system."""
        positions = self.calculate_positions()

        # Kinetic energy
        if self.pendulum_type == "simple":
            ke = 0.5 * self.angular_vel1 * self.angular_vel1 * self.length1 * self.length1
        else:
            # For double pendulum, kinetic energy is more complex
            ke = (0.5 * self.angular_vel1 * self.angular_vel1 * self.length1 * self.length1 +
                  0.5 * self.angular_vel2 * self.angular_vel2 * self.length2 * self.length2 +
                  self.angular_vel1 * self.angular_vel2 * self.length1 * self.length2 * math.cos(self.angle1 - self.angle2))

        # Potential energy (relative to pivot point)
        if self.pendulum_type == "simple":
            pe = self.gravity * self.length1 * (1 - math.cos(self.angle1))
        else:
            pe = (self.gravity * self.length1 * (1 - math.cos(self.angle1)) +
                  self.gravity * (self.length1 * (1 - math.cos(self.angle1)) +
                                self.length2 * (1 - math.cos(self.angle2))))

        return ke + pe

    def update_plot(self, frame):
        """Update the plot for animation."""
        if self.paused:
            return self.get_plot_elements()

        # Update physics
        if self.pendulum_type == "simple":
            self.update_simple_pendulum()
        else:
            self.update_double_pendulum()

        # Calculate positions
        positions = self.calculate_positions()

        # Update pendulum lines and bobs
        self.line1.set_data([0, positions['x1']], [0, positions['y1']])
        self.bob1.center = (positions['x1'], positions['y1'])

        if self.pendulum_type == "double":
            self.line2.set_data([positions['x1'], positions['x2']], [positions['y1'], positions['y2']])
            self.bob2.center = (positions['x2'], positions['y2'])

            # Update trail
            if self.show_trail:
                self.trail_x.append(positions['x2'])
                self.trail_y.append(positions['y2'])
                if len(self.trail_x) > self.max_trail_length:
                    self.trail_x.pop(0)
                    self.trail_y.pop(0)
                self.trail_line.set_data(self.trail_x, self.trail_y)
        else:
            # Update trail for simple pendulum
            if self.show_trail:
                self.trail_x.append(positions['x1'])
                self.trail_y.append(positions['y1'])
                if len(self.trail_x) > self.max_trail_length:
                    self.trail_x.pop(0)
                    self.trail_y.pop(0)
                self.trail_line.set_data(self.trail_x, self.trail_y)

        # Update energy plot (less frequently for performance)
        energy_loss = 0.0  # Default value
        if self.show_energy and self.frame_count % self.energy_update_interval == 0:
            self.current_energy = self.calculate_total_energy()
            energy_loss = (self.initial_energy - self.current_energy) / self.initial_energy * 100

            # Update energy plot data (simulate time series)
            if not hasattr(self, 'energy_times'):
                self.energy_times = []
                self.energy_values = []

            self.energy_times.append(self.frame_count * self.time_step)
            self.energy_values.append(self.current_energy)

            # Keep only last 200 points (reduced for performance)
            if len(self.energy_times) > 200:
                self.energy_times.pop(0)
                self.energy_values.pop(0)

            self.energy_line.set_data(self.energy_times, self.energy_values)
            self.energy_ax.relim()
            self.energy_ax.autoscale_view()

        self.frame_count += 1

        # Update info text
        info = ".1f"".1f"".1f"".1f"".3f"".1f"f"""
Angle 1: {math.degrees(self.angle1):.1f}°
Angular Vel 1: {self.angular_vel1:.3f} rad/s
{f"Angle 2: {math.degrees(self.angle2):.1f}°" if self.pendulum_type == "double" else ""}
{f"Angular Vel 2: {self.angular_vel2:.3f} rad/s" if self.pendulum_type == "double" else ""}
Energy Loss: {energy_loss:.1f}%""" if self.show_energy else ""

        self.info_text.set_text(info)

        return self.get_plot_elements()

    def get_plot_elements(self):
        """Get all plot elements for animation."""
        elements = [self.line1, self.bob1, self.trail_line, self.info_text]
        if self.pendulum_type == "double":
            elements.extend([self.line2, self.bob2])
        if self.show_energy:
            elements.append(self.energy_line)
        return elements

    def on_key_press(self, event):
        """Handle key press events."""
        if event.key == ' ':
            self.paused = not self.paused
        elif event.key == 'r':
            self.reset()
        elif event.key == 't':
            self.show_trail = not self.show_trail
            if not self.show_trail:
                self.trail_x.clear()
                self.trail_y.clear()
                self.trail_line.set_data([], [])
        elif event.key == 'e':
            self.show_energy = not self.show_energy
            if not self.show_energy:
                self.energy_line.set_data([], [])
        elif event.key == 'q':
            plt.close(self.fig)

    def reset(self):
        """Reset the simulation."""
        self.angle1 = math.radians(60)
        self.angle2 = math.radians(45)
        self.angular_vel1 = 0.0
        self.angular_vel2 = 0.0
        self.trail_x.clear()
        self.trail_y.clear()
        self.trail_line.set_data([], [])
        if hasattr(self, 'energy_times'):
            self.energy_times.clear()
            self.energy_values.clear()
            self.energy_line.set_data([], [])
        self.initial_energy = self.calculate_total_energy()
        self.current_energy = self.initial_energy
        self.paused = False

    def run(self):
        """Run the visual simulation."""
        # Connect key press event
        self.fig.canvas.mpl_connect('key_press_event', self.on_key_press)

        # Create animation (performance-optimized frame rate)
        ani = animation.FuncAnimation(self.fig, self.update_plot,
                                    frames=None, interval=self.animation_interval, blit=True,
                                    cache_frame_data=False)

        plt.show()


def main():
    """Main function to run the visual pendulum simulator."""
    import argparse

    parser = argparse.ArgumentParser(description='Visual Pendulum Simulator')
    parser.add_argument('--type', choices=['simple', 'double'], default='simple',
                       help='Type of pendulum')
    parser.add_argument('--length1', type=int, default=200,
                       help='Length of first pendulum (pixels)')
    parser.add_argument('--length2', type=int, default=150,
                       help='Length of second pendulum (pixels)')
    parser.add_argument('--angle1', type=float, default=60,
                       help='Initial angle of first pendulum (degrees)')
    parser.add_argument('--angle2', type=float, default=45,
                       help='Initial angle of second pendulum (degrees)')
    parser.add_argument('--gravity', type=float, default=9.81,
                       help='Gravity acceleration (m/s^2)')
    parser.add_argument('--damping', type=float, default=0.999,
                       help='Damping factor (0.9-1.0)')
    parser.add_argument('--performance', action='store_true',
                       help='Enable performance mode (lower frame rate, shorter trails)')

    args = parser.parse_args()

    # Create and run simulator
    simulator = VisualPendulumSimulator(
        pendulum_type=args.type,
        length1=args.length1,
        length2=args.length2,
        angle1=args.angle1,
        angle2=args.angle2,
        gravity=args.gravity,
        damping=args.damping,
        performance_mode=args.performance
    )

    simulator.run()


if __name__ == "__main__":
    main()