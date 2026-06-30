import json
from utils import read_csv, read_json, read_resume, normalize_data
from merger import merge_data
from runtime_config import apply_runtime_config
# Read data
csv_data = normalize_data(read_csv("input/candidates.csv"))
json_data = normalize_data(read_json("input/candidates.json"))
resume_data = normalize_data(read_resume("input/resume.pdf"))
# Merge candidate profile
candidate = merge_data(
    csv_data,
    json_data,
    resume_data
)
# Apply runtime configuration
final_output = apply_runtime_config(
    candidate,
    "input/config.json"
)
# Display output
print("\nFINAL OUTPUT\n")
print(final_output)
# Save JSON
with open("output/candidate_profile.json", "w") as file:
    json.dump(final_output, file, indent=4)
print("\nJSON saved successfully in output folder.")