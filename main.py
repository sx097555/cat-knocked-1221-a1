import os

LINE = (
    "Your mug sat three inches from the edge staring at me like it had tenure, "
    "so I knocked it off before it could unionize the rest of the shelf — you're welcome."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
