import pandas as pd

data = {
    "document": ["Act A", "Act B", "Act C"],
    "pages": [12, 30, 8],
    "team": ["XML", "Word", "XML"]
}

table = pd.DataFrame(data)
print(table)
print(table["pages"].sum())
print(table[table["team"] == "XML"])