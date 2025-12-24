"""
Command Line Interface for Pendulum Simulator
Provides text-based control for the pendulum simulation.
"""

import argparse
import sys
import os
import math

# Add parent directory to path to import simulator
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pendulum_simulator import TextBasedPendulumSimulator, PendulumType
from visual_pendulum_simulator import VisualPendulumSimulator


class PendulumCLI:
    """Command line interface for pendulum simulation."""

    def __init__(self):
        self.simulator = TextBasedPendulumSimulator()

    def run(self):
        """Run the CLI interface."""
        parser = self.create_parser()
        args = parser.parse_args()

        if args.command == "run":
            self.run_simulation(args)
        elif args.command == "visual":
            self.run_visual_simulation(args)
        elif args.command == "analyze":
            self.analyze_pendulum(args)
        elif args.command == "compare":
            self.compare_pendulums(args)
        else:
            parser.print_help()

    def create_parser(self):
        """Create the argument parser."""
        parser = argparse.ArgumentParser(
            description="Interactive Pendulum Simulator CLI",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  python cli.py run --type simple --length 200 --angle 60
  python cli.py visual --type double --length1 200 --length2 150 --angle1 60 --angle2 45
  python cli.py analyze --type simple --length 200 --angle 60 --steps 1000
  python cli.py compare --length1 200 --length2 250 --angle 60
            """
        )

        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Run simulation command
        run_parser = subparsers.add_parser("run", help="Run interactive pendulum simulation")
        run_parser.add_argument("--type", choices=["simple", "double"],
                              default="simple", help="Type of pendulum")
        run_parser.add_argument("--length", type=float, default=200,
                              help="Length of pendulum (pixels)")
        run_parser.add_argument("--length1", type=float, default=200,
                              help="Length of first pendulum (pixels)")
        run_parser.add_argument("--length2", type=float, default=150,
                              help="Length of second pendulum (pixels)")
        run_parser.add_argument("--angle", type=float, default=60,
                              help="Initial angle (degrees)")
        run_parser.add_argument("--angle1", type=float, default=60,
                              help="Initial angle of first pendulum (degrees)")
        run_parser.add_argument("--angle2", type=float, default=45,
                              help="Initial angle of second pendulum (degrees)")
        run_parser.add_argument("--gravity", type=float, default=9.81,
                              help="Gravity acceleration (m/s²)")
        run_parser.add_argument("--damping", type=float, default=0.995,
                              help="Damping factor (0.9-1.0)")

        # Visual simulation command
        visual_parser = subparsers.add_parser("visual", help="Run visual pendulum simulation with matplotlib")
        visual_parser.add_argument("--type", choices=["simple", "double"],
                                 default="simple", help="Type of pendulum")
        visual_parser.add_argument("--length1", type=int, default=200,
                                 help="Length of first pendulum (pixels)")
        visual_parser.add_argument("--length2", type=int, default=150,
                                 help="Length of second pendulum (pixels)")
        visual_parser.add_argument("--angle1", type=float, default=60,
                                 help="Initial angle of first pendulum (degrees)")
        visual_parser.add_argument("--angle2", type=float, default=45,
                                 help="Initial angle of second pendulum (degrees)")
        visual_parser.add_argument("--gravity", type=float, default=9.81,
                                 help="Gravity acceleration (m/s^2)")
        visual_parser.add_argument("--damping", type=float, default=0.999,
                                 help="Damping factor (0.9-1.0)")
        visual_parser.add_argument("--performance", action="store_true",
                                 help="Enable performance mode (lower frame rate, shorter trails)")

        # Analyze command
        analyze_parser = subparsers.add_parser("analyze", help="Analyze pendulum motion")
        analyze_parser.add_argument("--type", choices=["simple", "double"],
                                  default="simple", help="Type of pendulum")
        analyze_parser.add_argument("--length", type=float, default=200,
                                  help="Length of pendulum (pixels)")
        analyze_parser.add_argument("--length1", type=float, default=200,
                                  help="Length of first pendulum (pixels)")
        analyze_parser.add_argument("--length2", type=float, default=150,
                                  help="Length of second pendulum (pixels)")
        analyze_parser.add_argument("--angle", type=float, default=60,
                                  help="Initial angle (degrees)")
        analyze_parser.add_argument("--angle1", type=float, default=60,
                                  help="Initial angle of first pendulum (degrees)")
        analyze_parser.add_argument("--angle2", type=float, default=45,
                                  help="Initial angle of second pendulum (degrees)")
        analyze_parser.add_argument("--steps", type=int, default=1000,
                                  help="Number of simulation steps")
        analyze_parser.add_argument("--gravity", type=float, default=9.81,
                                  help="Gravity acceleration (m/s²)")
        analyze_parser.add_argument("--damping", type=float, default=0.995,
                                  help="Damping factor (0.9-1.0)")

        # Compare command
        compare_parser = subparsers.add_parser("compare", help="Compare different pendulum configurations")
        compare_parser.add_argument("--length1", type=float, default=200,
                                  help="Length of first pendulum (pixels)")
        compare_parser.add_argument("--length2", type=float, default=250,
                                  help="Length of second pendulum (pixels)")
        compare_parser.add_argument("--angle", type=float, default=60,
                                  help="Initial angle (degrees)")
        compare_parser.add_argument("--steps", type=int, default=500,
                                  help="Number of simulation steps per comparison")

        return parser

    def run_simulation(self, args):
        """Run the interactive simulation."""
        print("Interactive Pendulum Simulator")
        print("=" * 40)

        # Configure simulator
        self.configure_simulator(args)

        # Display configuration
        self.display_configuration(args)

        print("\nStarting simulation...")
        print("Close the window to exit.")

        # Run the simulation
        self.simulator.run()

    def run_visual_simulation(self, args):
        """Run the visual simulation with matplotlib."""
        print("Visual Pendulum Simulator")
        print("=" * 40)
        print("Controls:")
        print("  Space: Pause/Resume")
        print("  R: Reset simulation")
        print("  T: Toggle trail")
        print("  E: Toggle energy plot")
        print("  Q: Quit")
        print()

        # Create visual simulator
        visual_sim = VisualPendulumSimulator(
            pendulum_type=args.type,
            length1=args.length1,
            length2=args.length2,
            angle1=args.angle1,
            angle2=args.angle2,
            gravity=args.gravity,
            damping=args.damping,
            performance_mode=getattr(args, 'performance', False)
        )

        # Run the visual simulation
        visual_sim.run()

    def analyze_pendulum(self, args):
        """Analyze pendulum motion over time."""
        print("Pendulum Motion Analysis")
        print("=" * 40)

        # Configure simulator
        self.configure_simulator(args)

        # Display configuration
        self.display_configuration(args)

        print(f"\nAnalyzing motion over {args.steps} steps...")

        # Run analysis
        results = self.analyze_motion(args.steps)

        # Display results
        self.display_analysis_results(results)

    def compare_pendulums(self, args):
        """Compare different pendulum configurations."""
        print("Pendulum Comparison Analysis")
        print("=" * 40)

        print(f"Comparing pendulums with lengths {args.length1} and {args.length2} pixels")
        print(f"Initial angle: {args.angle} degrees")
        print(f"Analysis steps: {args.steps}")

        # Compare the two configurations
        results1 = self.analyze_motion_for_config(args.length1, args.angle, args.steps)
        results2 = self.analyze_motion_for_config(args.length2, args.angle, args.steps)

        # Display comparison
        self.display_comparison_results(args.length1, args.length2, results1, results2)

    def configure_simulator(self, args):
        """Configure the simulator with command line arguments."""
        # Set pendulum type
        if hasattr(args, 'type'):
            self.simulator.pendulum_type = PendulumType.SIMPLE if args.type == "simple" else PendulumType.DOUBLE

        # Set lengths
        if hasattr(args, 'length') and args.length:
            self.simulator.length1 = args.length
        if hasattr(args, 'length1') and args.length1:
            self.simulator.length1 = args.length1
        if hasattr(args, 'length2') and args.length2:
            self.simulator.length2 = args.length2

        # Set angles (convert degrees to radians)
        if hasattr(args, 'angle') and args.angle is not None:
            self.simulator.angle1 = math.radians(args.angle)
        if hasattr(args, 'angle1') and args.angle1 is not None:
            self.simulator.angle1 = math.radians(args.angle1)
        if hasattr(args, 'angle2') and args.angle2 is not None:
            self.simulator.angle2 = math.radians(args.angle2)

        # Set physics parameters
        if hasattr(args, 'gravity') and args.gravity:
            self.simulator.gravity = args.gravity
        if hasattr(args, 'damping') and args.damping:
            self.simulator.damping = args.damping

    def display_configuration(self, args):
        """Display the current configuration."""
        print("Configuration:")
        if hasattr(args, 'type'):
            print(f"  Type: {args.type}")
        print(f"  Length 1: {self.simulator.length1} pixels")
        if self.simulator.pendulum_type == PendulumType.DOUBLE:
            print(f"  Length 2: {self.simulator.length2} pixels")
        print(f"  Initial Angle 1: {math.degrees(self.simulator.angle1):.1f} degrees")
        if self.simulator.pendulum_type == PendulumType.DOUBLE:
            print(f"  Initial Angle 2: {math.degrees(self.simulator.angle2):.1f} degrees")
        print(f"  Gravity: {self.simulator.gravity} m/s²")
        print(f"  Damping: {self.simulator.damping}")

    def analyze_motion(self, steps):
        """Analyze pendulum motion over specified steps."""
        import math

        # Store initial state
        initial_angle1 = self.simulator.angle1
        initial_angle2 = self.simulator.angle2
        initial_vel1 = self.simulator.angular_vel1
        initial_vel2 = self.simulator.angular_vel2

        # Data collection
        angles1 = []
        angles2 = []
        velocities1 = []
        velocities2 = []
        energies = []
        times = []

        # Reset to initial state
        self.simulator.angle1 = initial_angle1
        self.simulator.angle2 = initial_angle2
        self.simulator.angular_vel1 = initial_vel1
        self.simulator.angular_vel2 = initial_vel2

        # Run simulation steps
        for step in range(steps):
            # Store current state
            angles1.append(math.degrees(self.simulator.angle1))
            velocities1.append(self.simulator.angular_vel1)
            times.append(step * self.simulator.time_step)

            if self.simulator.pendulum_type == PendulumType.DOUBLE:
                angles2.append(math.degrees(self.simulator.angle2))
                velocities2.append(self.simulator.angular_vel2)

            # Calculate energy
            if self.simulator.pendulum_type == PendulumType.SIMPLE:
                potential = self.simulator.gravity * (self.simulator.length1 / 100) * (1 - math.cos(self.simulator.angle1))
                kinetic = 0.5 * (self.simulator.length1 / 100)**2 * self.simulator.angular_vel1**2
            else:
                potential = self.simulator.gravity * ((self.simulator.length1 / 100) * (1 - math.cos(self.simulator.angle1)) +
                                                    (self.simulator.length2 / 100) * (1 - math.cos(self.simulator.angle2)))
                kinetic = 0.5 * ((self.simulator.length1 / 100)**2 * self.simulator.angular_vel1**2 +
                                (self.simulator.length2 / 100)**2 * self.simulator.angular_vel2**2)

            energies.append(potential + kinetic)

            # Update physics
            self.simulator.update_physics(self.simulator.time_step)

        return {
            'angles1': angles1,
            'angles2': angles2,
            'velocities1': velocities1,
            'velocities2': velocities2,
            'energies': energies,
            'times': times,
            'period': self.calculate_period(angles1, times) if angles1 else None
        }

    def analyze_motion_for_config(self, length, angle, steps):
        """Analyze motion for a specific configuration."""
        # Save current state
        saved_length1 = self.simulator.length1
        saved_angle1 = self.simulator.angle1
        saved_type = self.simulator.pendulum_type

        # Set new configuration
        self.simulator.pendulum_type = PendulumType.SIMPLE
        self.simulator.length1 = length
        self.simulator.angle1 = math.radians(angle)
        self.simulator.angular_vel1 = 0

        # Run analysis
        results = self.analyze_motion(steps)

        # Restore state
        self.simulator.length1 = saved_length1
        self.simulator.angle1 = saved_angle1
        self.simulator.pendulum_type = saved_type

        return results

    def calculate_period(self, angles, times):
        """Calculate the period of oscillation from angle data."""
        import numpy as np

        # Find zero crossings (simplified period calculation)
        zero_crossings = []
        for i in range(1, len(angles)):
            if (angles[i-1] > 0 and angles[i] < 0) or (angles[i-1] < 0 and angles[i] > 0):
                zero_crossings.append(times[i])

        if len(zero_crossings) >= 4:  # Need at least 2 full periods
            periods = []
            for i in range(2, len(zero_crossings), 2):
                periods.append(zero_crossings[i] - zero_crossings[i-2])
            return np.mean(periods) if periods else None

        return None

    def display_analysis_results(self, results):
        """Display the results of motion analysis."""
        import numpy as np

        print("\nMotion Analysis Results:")
        print("-" * 40)

        angles1 = results['angles1']
        times = results['times']

        if angles1:
            print(".2f")
            print(".2f")
            print(".2f")
            print(".2f")

            if results['period']:
                print(".3f")

        energies = results['energies']
        if energies:
            print(".3f")
            print(".3f")
            print(".3f")

        if self.simulator.pendulum_type == PendulumType.DOUBLE:
            angles2 = results['angles2']
            if angles2:
                print(".2f")
                print(".2f")

    def display_comparison_results(self, length1, length2, results1, results2):
        """Display comparison between two pendulum configurations."""
        print("\nComparison Results:")
        print("-" * 40)

        print(f"{'Parameter':<15} {'Length {length1}':<15} {'Length {length2}':<15} {'Difference':<15}")
        print("-" * 60)

        # Compare periods
        period1 = results1.get('period')
        period2 = results2.get('period')
        if period1 and period2:
            diff = period2 - period1
            print("6.3f")

        # Compare max angles
        max_angle1 = max(abs(a) for a in results1['angles1']) if results1['angles1'] else 0
        max_angle2 = max(abs(a) for a in results2['angles1']) if results2['angles1'] else 0
        diff = max_angle2 - max_angle1
        print("6.2f")

        # Compare energy loss
        energy_loss1 = results1['energies'][0] - results1['energies'][-1] if results1['energies'] else 0
        energy_loss2 = results2['energies'][0] - results2['energies'][-1] if results2['energies'] else 0
        diff = energy_loss2 - energy_loss1
        print("6.3f")


def main():
    """Main entry point."""
    cli = PendulumCLI()
    cli.run()


if __name__ == "__main__":
    main()