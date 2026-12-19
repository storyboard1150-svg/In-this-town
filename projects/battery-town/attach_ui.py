import json, sys
from pathlib import Path

root = Path(__file__).parent
final_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "final.json"
ui_path = Path(sys.argv[2]) if len(sys.argv) > 2 else root / "ui.json"
final = json.loads(final_path.read_text())
final["ui"] = json.loads(ui_path.read_text())
final_path.write_text(json.dumps(final))
print(f"Attached {len(final['ui'])} GameUI items into {final_path}")
