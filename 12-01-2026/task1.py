import json

with open("sample.json", "w") as out:
    out.write(json.dumps({
        "Name": "Nikola",
        "Age": 19
    }))
