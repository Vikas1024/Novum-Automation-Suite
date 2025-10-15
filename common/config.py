import os
import yaml

CONFIG = {}

def load_config(env=None):
    global CONFIG
    env = env or os.getenv("ENV", "dev")
    config_file = f"config/{env}.yaml"

    if not os.path.exists(config_file):
        print(f"Warning: Config file {config_file} not found. Using empty defaults.")
        CONFIG = {}
    else:
        with open(config_file, "r") as f:
            CONFIG = yaml.safe_load(f) or {}

    return CONFIG

# initialize on import
CONFIG = load_config()