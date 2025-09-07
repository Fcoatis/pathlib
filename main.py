import os
from pathlib import Path

#for p in Path().iterdir():
#    print(p)

my_dir = Path("Directory_1")
my_file = Path("file_1.txt")

new_file = my_dir / "new_file.txt"

print(my_dir.name)
print(my_file.name)
