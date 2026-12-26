import os

ENTRY = (
    "The dots typed for a minute, then vanished; somewhere is a "
    "paragraph about my cooking even its author couldn't defend."
)

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(
    os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8"
) as entry_file:
    entry_file.write(ENTRY)
