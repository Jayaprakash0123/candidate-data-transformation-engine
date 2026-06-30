import json

def project(candidate, config_path):

    with open(config_path, "r") as file:
        config = json.load(file)

    output = {}

    for field in config.get("fields", []):

        if field in candidate:
            output[field] = candidate[field]

    return output