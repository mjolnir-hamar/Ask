import yaml
import argparse

from ask.config import AskConfig
from ask.orchestrator import Orchestrator


def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("-c", "--config", required=True)
    return parser.parse_args()

def main():
    args = get_args()

    with open(args.config, "r") as _y:
        ask_config = AskConfig(**yaml.safe_load(_y))

    orch = Orchestrator(ask_config)
    orch()


if __name__ == "__main__":
    main()
