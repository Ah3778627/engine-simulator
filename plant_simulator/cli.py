"""Command-line interface for the Plant Simulator."""

import argparse
import sys
from .simulator import PlantSimulator


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Plant Biology Simulator - Focus on Marijuana Cultivation",
        prog="python -m plant_simulator.cli"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # list-systems command
    subparsers.add_parser("list-systems", help="List all plant systems")

    # list-parts command
    list_parts_parser = subparsers.add_parser("list-parts", help="List parts in a plant system")
    list_parts_parser.add_argument(
        "--system", "-s",
        required=True,
        help="Plant system to list parts for"
    )

    # list-varieties command
    subparsers.add_parser("list-varieties", help="List marijuana varieties")

    # inspect-variety command
    inspect_variety_parser = subparsers.add_parser("inspect-variety", help="Inspect a marijuana variety")
    inspect_variety_parser.add_argument(
        "--variety", "-v",
        required=True,
        help="Marijuana variety to inspect"
    )

    # explain-term command
    explain_parser = subparsers.add_parser("explain", help="Explain a botanical term")
    explain_parser.add_argument(
        "--term", "-t",
        required=True,
        help="Term to explain"
    )
    explain_parser.add_argument(
        "--category", "-c",
        choices=["plant", "cloning"],
        default="plant",
        help="Category of term (plant or cloning)"
    )

    # list-stages command
    subparsers.add_parser("list-stages", help="List growing stages")

    # stage-info command
    stage_parser = subparsers.add_parser("stage-info", help="Get information about a growing stage")
    stage_parser.add_argument(
        "--stage", "-s",
        required=True,
        help="Growing stage to get info for"
    )

    # simulate command
    simulate_parser = subparsers.add_parser("simulate", help="Simulate a plant process")
    simulate_parser.add_argument(
        "--process",
        required=True,
        choices=["cloning", "growing_cycle", "photosynthesis", "cannabinoid_production"],
        help="Process to simulate"
    )
    simulate_parser.add_argument(
        "--variety",
        help="Marijuana variety for growing cycle simulation"
    )

    # analyze-compound command
    compound_parser = subparsers.add_parser("analyze-compound", help="Analyze a marijuana compound")
    compound_parser.add_argument(
        "--compound", "-c",
        required=True,
        help="Compound to analyze (THC, CBD, etc.)"
    )

    # list-compounds command
    list_compounds_parser = subparsers.add_parser("list-compounds", help="List marijuana compounds")
    list_compounds_parser.add_argument(
        "--type",
        help="Filter by compound type (cannabinoid, terpene, etc.)"
    )

    # cloning-tips command
    subparsers.add_parser("cloning-tips", help="Get essential cloning tips")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    simulator = PlantSimulator()

    try:
        if args.command == "list-systems":
            systems = simulator.list_plant_systems()
            print("Plant Systems:")
            for system in systems:
                print(f"  - {system}")

        elif args.command == "list-parts":
            parts = simulator.list_parts_in_system(args.system)
            print(f"Parts in {args.system} system:")
            for part in parts:
                print(f"  - {part}")

        elif args.command == "list-varieties":
            varieties = simulator.list_marijuana_varieties()
            print("Marijuana Varieties:")
            for variety in varieties:
                print(f"  - {variety}")

        elif args.command == "inspect-variety":
            variety_info = simulator.inspect_marijuana_variety(args.variety)
            print(f"\n{args.variety}")
            print("=" * len(args.variety))
            print(f"Description: {variety_info['description']}")
            print(f"THC Content: {variety_info['thc_content']}")
            print(f"Effects: {variety_info['effects']}")
            print(f"Uses: {variety_info['uses']}")
            print()

        elif args.command == "explain":
            term_info = simulator.explain_term(args.term, args.category)
            category_name = args.category.title()
            print(f"\n{args.term} ({category_name} Term)")
            print("=" * (len(args.term) + len(category_name) + 8))
            print(f"Definition: {term_info['definition']}")
            if 'marijuana_context' in term_info:
                print(f"Marijuana Context: {term_info['marijuana_context']}")
            if 'importance' in term_info:
                print(f"Importance: {term_info['importance']}")
            print()

        elif args.command == "list-stages":
            stages = simulator.list_growing_stages()
            print("Growing Stages:")
            for stage in stages:
                print(f"  - {stage}")

        elif args.command == "stage-info":
            stage_info = simulator.get_stage_info(args.stage)
            print(f"\n{args.stage} Stage")
            print("=" * (len(args.stage) + 6))
            print(f"Duration: {stage_info['duration']}")
            print(f"Description: {stage_info['description']}")
            print(f"Marijuana Context: {stage_info['marijuana_context']}")
            print(f"Requirements: {stage_info['requirements']}")
            print()

        elif args.command == "simulate":
            if args.process == "cloning":
                process_steps = simulator.simulate_cloning_process()
                print("\nMarijuana Cloning Process:")
                print("=" * 25)
                print(process_steps)
            elif args.process == "growing_cycle":
                variety = args.variety or "Cannabis Sativa"
                cycle_info = simulator.simulate_growing_cycle(variety)
                print(cycle_info)
            elif args.process == "photosynthesis":
                process_steps = simulator.simulate_photosynthesis()
                print("\nPhotosynthesis Simulation:")
                print("=" * 25)
                print(process_steps)
            elif args.process == "cannabinoid_production":
                process_steps = simulator.simulate_cannabinoid_production()
                print("\nCannabinoid Production Simulation:")
                print("=" * 35)
                print(process_steps)
            print()

        elif args.command == "analyze-compound":
            compound_info = simulator.analyze_compound(args.compound.upper())
            print(f"\n{args.compound.upper()}")
            print("=" * len(args.compound))
            print(f"Full Name: {compound_info['full_name']}")
            print(f"Type: {compound_info['type']}")
            print(f"Effects: {compound_info['effects']}")
            if 'medical_uses' in compound_info:
                print(f"Medical Uses: {compound_info['medical_uses']}")
            if 'notes' in compound_info:
                print(f"Notes: {compound_info['notes']}")
            print()

        elif args.command == "list-compounds":
            compounds = simulator.list_compounds_by_type(args.type)
            filter_text = f" ({args.type})" if args.type else ""
            print(f"Marijuana Compounds{filter_text}:")
            for compound in compounds:
                print(f"  - {compound}")

        elif args.command == "cloning-tips":
            tips = simulator.get_cloning_tips()
            print(tips)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()