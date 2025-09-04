import json

import yaml

with open("testdata/hello-world.json", "r") as f:
    config = json.load(f)

with open("testdata/hello-world.yaml", "w") as f:
    yaml.dump(config, f)
