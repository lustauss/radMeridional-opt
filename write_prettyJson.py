import json

path = "./examples/runs/radmeridional_optimization/"

input_file = "results.jsonl"
output_file = "results_pretty.json"

with open(path+input_file, "r") as f:
    content = f.read()

# Parse consecutive JSON objects (JSONL-style input)
decoder = json.JSONDecoder()
entries = []
pos = 0

while pos < len(content):
    # Skip whitespace and newlines
    while pos < len(content) and content[pos].isspace():
        pos += 1

    if pos >= len(content):
        break

    entry, pos = decoder.raw_decode(content, pos)
    entries.append(entry)

# Write each entry as an indented JSON object
with open(path+output_file, "w") as f:
    for entry in entries:
        json.dump(entry, f, indent=4)
        f.write("\n\n")

print(f"Formatted {len(entries)} entries into {output_file}")
