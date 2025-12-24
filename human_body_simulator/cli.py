"""Command-line interface for the Human Body Simulator."""

import argparse
import sys
from .simulator import Simulator


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Human Body Parts Simulator",
        prog="python -m human_body_simulator.cli"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # list-systems command
    subparsers.add_parser("list-systems", help="List all body systems")

    # list-parts command
    list_parts_parser = subparsers.add_parser("list-parts", help="List parts in a system")
    list_parts_parser.add_argument(
        "--system", "-s",
        required=True,
        help="Body system to list parts for"
    )

    # inspect command
    inspect_parser = subparsers.add_parser("inspect", help="Inspect a body part")
    inspect_parser.add_argument(
        "--part", "-p",
        required=True,
        help="Body part to inspect"
    )

    # simulate command
    simulate_parser = subparsers.add_parser("simulate", help="Simulate a physiological process")
    simulate_parser.add_argument(
        "--process",
        required=True,
        choices=["blood_flow", "digestion", "respiration", "nervous_signal"],
        help="Process to simulate"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    simulator = Simulator()

    try:
        if args.command == "list-systems":
            systems = simulator.list_systems()
            print("Body Systems:")
            for system in systems:
                print(f"  - {system}")

        elif args.command == "list-parts":
            parts = simulator.list_parts_in_system(args.system)
            print(f"Parts in {args.system} system:")
            for part in parts:
                print(f"  - {part}")

        elif args.command == "inspect":
            part_info = simulator.inspect_part(args.part)
            print(f"\n{args.part}")
            print("=" * len(args.part))
            print(f"System: {part_info['system']}")
            print(f"Description: {part_info['description']}")
            print(f"Functions: {', '.join(part_info['functions'])}")
            print(f"Facts: {', '.join(part_info['facts'])}")
            print()

        elif args.command == "simulate":
            process_steps = simulator.simulate_process(args.process)
            process_name = args.process.replace("_", " ").title()
            print(f"\n{process_name} Simulation:")
            print("=" * (len(process_name) + 11))
            print(process_steps)
            print()

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()