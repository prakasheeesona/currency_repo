"""
with open("currency_converter.py", "r") as file:
    content=file.read()
print(content)

with open("currency_converter.py", "r") as file:
     content=file.readlines()
 print(content)


with open("currency_converter_helo.py", "a") as file:
      file.write("Hello World")
      file.write("Hello World123")


from pathlib import Path
data="C:\\Users\\praka\\OneDrive\\Desktop\\currency_project"

for p in sorted(Path(data).iterdir()):
    if p.is_file():
        print(p.name)
        """
from pathlib import Path

#base = Path(__file__).parent
base=Path.cwd() 
print(base)

folder = base 
print(folder)

for p in sorted(folder.glob("*.py")):
    if p.is_file():
        print(p.name)

path = folder / "requirements.txt"
text = path.read_text(encoding="utf-8")
print(text)

