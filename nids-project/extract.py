import json
with open(r"D:\Programing\NDIS System\nids-project\archive\System.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)
for i, cell in enumerate(nb.get("cells", [])):
    if cell["cell_type"] == "code":
        print(f"\n# --- Cell {i} ---")
        print("".join(cell.get("source", [])))
