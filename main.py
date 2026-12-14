# Alarm clock bounty entry: the snooze button files a restraining order
import os

LINE = "I'd ring, but my snooze button filed a restraining order against your thumb — says the abuse is 'daily and intentional.'"

output_dir = "/output"
file_path = output_dir + os.sep + "entry.txt"

os.makedirs(output_dir, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
