"""Command-line interface for the Physics Simulator."""



import argparse

import sys

import json

from .simulator import PhysicsSimulator





def main():

    """Main CLI entry point."""

    parser = argparse.ArgumentParser(

        description="Physics Engine Simulator - Game Development Physics",

        prog="python -m physics_simulator.cli"

    )



    subparsers = parser.add_subparsers(dest="command", help="Available commands")



    # explain-law command

    explain_law_parser = subparsers.add_parser("explain-law", help="Explain Newton's laws")

    explain_law_parser.add_argument(

        "--law", "-l",

        type=int,

        choices=[1, 2, 3],

        required=True,

        help="Newton's law number (1, 2, or 3)"

    )



    # integration-method command

    integration_parser = subparsers.add_parser("integration-method", help="Explain integration methods")

    integration_parser.add_argument(

        "--method", "-m",

        choices=["Euler Integration", "Verlet Integration", "Runge-Kutta 4th Order", "Semi-Implicit Euler"],

        required=True,

        help="Integration method to explain"

    )



    # simulate-euler command

    euler_parser = subparsers.add_parser("simulate-euler", help="Simulate Euler integration")

    euler_parser.add_argument("--initial-pos", type=float, default=0, help="Initial position")

    euler_parser.add_argument("--initial-vel", type=float, default=0, help="Initial velocity")

    euler_parser.add_argument("--force", type=float, default=10, help="Applied force")

    euler_parser.add_argument("--mass", type=float, default=1, help="Object mass")

    euler_parser.add_argument("--steps", type=int, default=10, help="Simulation steps")



    # simulate-projectile command

    projectile_parser = subparsers.add_parser("simulate-projectile", help="Simulate projectile motion")

    projectile_parser.add_argument("--velocity", type=float, default=20, help="Initial velocity (m/s)")

    projectile_parser.add_argument("--angle", type=float, default=45, help="Launch angle (degrees)")

    projectile_parser.add_argument("--height", type=float, default=0, help="Initial height (m)")



    # simulate-pendulum command

    pendulum_parser = subparsers.add_parser("simulate-pendulum", help="Simulate pendulum motion")

    pendulum_parser.add_argument("--length", type=float, default=1.0, help="Pendulum length (m)")

    pendulum_parser.add_argument("--angle", type=float, default=30, help="Initial angle (degrees)")

    pendulum_parser.add_argument("--damping", type=float, default=0.0, help="Damping coefficient")

    pendulum_parser.add_argument("--steps", type=int, default=100, help="Simulation steps")



    # simulate-collision command

    collision_parser = subparsers.add_parser("simulate-collision", help="Simulate 1D collision")

    collision_parser.add_argument("--mass1", type=float, default=1, help="Mass of first object")

    collision_parser.add_argument("--vel1", type=float, default=5, help="Velocity of first object")

    collision_parser.add_argument("--mass2", type=float, default=1, help="Mass of second object")

    collision_parser.add_argument("--vel2", type=float, default=-3, help="Velocity of second object")

    collision_parser.add_argument("--restitution", type=float, default=0.8, help="Coefficient of restitution")



    # stability-test command

    stability_parser = subparsers.add_parser("stability-test", help="Test integration stability")

    stability_parser.add_argument("--omega", type=float, default=10, help="Angular frequency")

    stability_parser.add_argument("--method", choices=["euler", "semi_implicit", "verlet"], default="euler", help="Integration method")

    stability_parser.add_argument("--steps", type=int, default=100, help="Simulation steps")



    # constraint-solver command

    constraint_parser = subparsers.add_parser("constraint-solver", help="Demonstrate constraint solving")

    constraint_parser.add_argument("--iterations", type=int, default=10, help="Solver iterations")



    # complexity-analysis command

    subparsers.add_parser("complexity-analysis", help="Analyze physics engine complexity")



    # performance-bottlenecks command

    subparsers.add_parser("performance-bottlenecks", help="Analyze performance bottlenecks")



    args = parser.parse_args()



    if not args.command:

        parser.print_help()

        return



    simulator = PhysicsSimulator()



    try:

        if args.command == "explain-law":

            law_info = simulator.explain_newtons_law(args.law)

            print(f"\nNewton's {args.law} Law")

            print("=" * (15 + len(str(args.law))))

            print(f"Statement: {law_info['statement']}")

            print(f"Equation: {law_info['equation']}")

            print(f"Game Context: {law_info['game_context']}")

            print(f"Complexity: {law_info['complexity']}")

            print()



        elif args.command == "integration-method":

            method_info = simulator.demonstrate_integration_method(args.method)

            print(f"\n{args.method}")

            print("=" * len(args.method))

            print(f"Description: {method_info['description']}")

            print(f"Advantages: {method_info['advantages']}")

            print(f"Disadvantages: {method_info['disadvantages']}")

            print(f"Game Usage: {method_info['game_usage']}")

            print(f"Stability: {method_info['stability']}")

            if 'equations' in method_info:

                print(f"Equations: {method_info['equations']}")

            print()



        elif args.command == "simulate-euler":

            result = simulator.simulate_euler_integration(

                args.initial_pos, args.initial_vel, args.force, args.mass, args.steps

            )

            print(f"\n{result['description']}")

            print("=" * len(result['description']))

            print(f"Parameters: {result['parameters']}")

            print(f"Timestep: {result['timestep']}s")

            print(f"Final position: {result['final_position']:.3f}m")

            print(f"Final velocity: {result['final_velocity']:.3f}m/s")

            print(f"Analytical final position: {result['analytical_final_pos']:.3f}m")

            print(f"Error: {abs(result['final_position'] - result['analytical_final_pos']):.3f}m")

            print()



        elif args.command == "simulate-projectile":

            result = simulator.simulate_projectile_motion(args.velocity, args.angle, args.height)

            print(f"\n{result['description']}")

            print("=" * len(result['description']))

            print("Analytical Results:")

            print(".3f")

            print(".3f")

            print(".3f")

            print("Numerical Results:")

            print(".3f")

            print(".3f")

            print("Error Analysis:")

            print(".3f")

            print(".3f")

            print()



        elif args.command == "simulate-pendulum":

            result = simulator.simulate_pendulum(args.length, args.angle, args.damping, args.steps)

            print(f"\n{result['description']}")

            print("=" * len(result['description']))

            print("Parameters:")

            print(f"  Length: {result['parameters']['length']}m")

            print(f"  Initial angle: {result['parameters']['initial_angle']}°")

            print(f"  Damping: {result['parameters']['damping_coefficient']}")

            print(f"  Timestep: {result['parameters']['timestep']}s")

            print("Period Analysis:")

            print(".3f")

            if result['numerical_period']:

                print(".3f")

                print(".3f")

            print("Energy Conservation:")

            print(".6f")

            print(".2%")

            print()



        elif args.command == "simulate-collision":

            result = simulator.simulate_collision_response(

                args.mass1, args.vel1, args.mass2, args.vel2, args.restitution

            )

            print(f"\n{result['description']}")

            print("=" * len(result['description']))

            print("Initial State:")

            print(".3f")

            print(".3f")

            print(".3f")

            print("Final State:")

            print(".3f")

            print(".3f")

            print(".3f")

            print(f"Momentum conserved: {result['momentum_conserved']}")

            print("Energy Analysis:")

            print(".3f")

            print(".3f")

            print(".3f")

            print(".1%")

            print(f"Collision type: {result['collision_type']}")

            print()



        elif args.command == "stability-test":

            result = simulator.demonstrate_integration_stability(args.omega, args.method, args.steps)

            print(f"\n{result['description']}")

            print("=" * len(result['description']))

            print("Stability Criterion:")

            print(".6f")

            print(".6f")

            print(f"Is stable: {result['stability_criterion']['is_stable']}")

            print("Error Analysis:")

            print(".6f")

            print(".6f")

            print(".6f")

            print("Stability Assessment:")

            print(f"  Exploded: {result['stability_assessment']['exploded']}")

            print(f"  Energy conserved: {result['stability_assessment']['energy_conserved']}")

            print(f"  Amplitude trend: {result['stability_assessment']['amplitude_trend']}")

            print(f"  Overall stability: {result['stability_assessment']['overall_stability']}")

            print()



        elif args.command == "constraint-solver":

            result = simulator.demonstrate_constraint_solver(args.iterations)

            print(f"\n{result['description']}")

            print("=" * len(result['description']))

            print("Initial State:")

            print(f"  p1: {result['initial_state']['p1']}")

            print(f"  p2: {result['initial_state']['p2']}")

            print(".3f")

            print("Final State:")

            print(f"  p1: {result['final_state']['p1']}")

            print(f"  p2: {result['final_state']['p2']}")

            print(".3f")

            print(".6f")

            print(f"Iterations: {result['iterations']}")

            print()



        elif args.command == "complexity-analysis":

            complexities = simulator.explain_physics_engine_complexity()

            print("\nWhy Physics Engines Are Complex in Game Development")

            print("=" * 55)

            for aspect, explanation in complexities.items():

                print(f"• {aspect.replace('_', ' ').title()}: {explanation}")

            print()



        elif args.command == "performance-bottlenecks":

            bottlenecks = simulator.analyze_performance_bottlenecks()

            print("\nPhysics Engine Performance Bottlenecks")

            print("=" * 40)

            for bottleneck, details in bottlenecks.items():

                print(f"\n{bottleneck.replace('_', ' ').title()}:")

                print(f"  Complexity: {details['complexity']}")

                print(f"  Solutions: {details['solutions']}")

                print(f"  Game Impact: {details['game_impact']}")

            print()



    except ValueError as e:

        print(f"Error: {e}", file=sys.stderr)

        sys.exit(1)





if __name__ == "__main__":

    main()

