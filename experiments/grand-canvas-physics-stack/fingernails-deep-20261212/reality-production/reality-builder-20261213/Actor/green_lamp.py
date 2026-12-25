from pathlib import Path
import json
from builder import run

scene = json.loads(Path("examples/lamp.json").read_text())
scene["id"] = "green-reading-light"
finish = scene["materials"]["toasted-copper"]
finish.update(rgb=[0.035, 0.21, 0.13], metallic=0.1, roughness=0.31)
recipe = Path("green-reading-light.json")
with recipe.open("x") as out:
    json.dump(scene, out, indent=2)
run(recipe, "green-light", quick=True)
