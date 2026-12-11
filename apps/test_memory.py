import json

MEMORY_FILE = r"E:\HANUMAN_AI\memory\facts.json"

# Open the JSON file
with open(MEMORY_FILE, "r", encoding="utf-8") as file:

    # Convert JSON data into a Python dictionary
    facts = json.load(file)

# Retrieve the favorite subject
favorite = facts["favorite_subject"]

print("My favorite subject is:", favorite)