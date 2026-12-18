import json, pathlib
fin_p = pathlib.Path("projects/step-power/final.json")
ui_p = pathlib.Path("projects/step-power/ui.json")
fin = json.loads(fin_p.read_text())
fin["ui"] = json.loads(ui_p.read_text())
fin_p.write_text(json.dumps(fin))
print(f"Attached {len(fin['ui'])} GameUI cards into final.json")
