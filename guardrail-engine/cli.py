import argparse
from .engine import run_engine


def main():
    parser = argparse.ArgumentParser(
        description="Policy-driven AI guardrail engine"
    )
    parser.add_argument(
        "--policies", default="policies.json", help="Path to policies.json"
    )
    parser.add_argument(
        "--inputs", default="inputs.json", help="Path to inputs.json"
    )
    parser.add_argument(
        "--output", default="output.json", help="Path to output.json"
    )
    args = parser.parse_args()

    run_engine(args.policies, args.inputs, args.output)


if __name__ == "__main__":
    main()
import argparse
from .engine import run_engine


def main():
    parser = argparse.ArgumentParser(
        description="Policy-driven AI guardrail engine"
    )
    parser.add_argument(
        "--policies", default="policies.json", help="Path to policies.json"
    )
    parser.add_argument(
        "--inputs", default="inputs.json", help="Path to inputs.json"
    )
    parser.add_argument(
        "--output", default="output.json", help="Path to output.json"
    )
    args = parser.parse_args()

    run_engine(args.policies, args.inputs, args.output)


if __name__ == "__main__":
    main()
