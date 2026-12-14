import os

LINE = "Running 10 late — my grandma called to ask if I'd eaten, and hanging up on that is illegal in our family."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
