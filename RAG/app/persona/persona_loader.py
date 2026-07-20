import json
from pathlib import Path

BASE_PATH = Path(__file__).parent

def load_persona(collection_name :  str):
    persona_folder = BASE_PATH / collection_name
    config_file = persona_folder / "config.json"

    if not config_file.exists():
        raise FileNotFoundError("config file not found ", collection_name )
    
    system_prompt = persona_folder / "system_prompt.txt"

    if not system_prompt.exists():
        raise FileNotFoundError("system prompt is not found ", collection_name)

    with open(config_file, "r", encoding="utf-8") as f:
        config = json.load(f)

    with open(system_prompt, 'r', encoding="utf-8") as f:
        config["system_prompt"] = f.read()

    return config