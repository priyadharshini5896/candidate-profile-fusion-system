import json
def apply_runtime_config(candidate, config_path):
    with open(config_path, "r") as file:
        config = json.load(file)
    output = {}

    # Include selected fields
    for field in config["include_fields"]:
        if field in candidate:
            value = candidate[field]
            # Handle missing values
            if value is None and config["missing_value"] == "omit":
                continue
            # Rename fields if needed
            new_name = config.get("rename", {}).get(field, field)
            output[new_name] = value
    # Remove confidence if disabled
    if not config.get("include_confidence", True):
        output.pop("confidence_score", None)
    if not config.get("include_confidence", True):    
        if "provenance" in output:
            output["provenance"].pop("confidence_score",None)
    # Remove provenance if disabled
    if not config.get("include_provenance", True):
        output.pop("provenance", None)
    return output