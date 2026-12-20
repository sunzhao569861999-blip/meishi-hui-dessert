import os
# 美食汇 · 甜品: a toddler trades broccoli trees for cake
line = "I eat three broccoli trees, you give me TWO cakes, and we both pretend bedtime is broken."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
