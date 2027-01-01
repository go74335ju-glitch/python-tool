import shutil
import site
print("""
\033[35m========《python tools》========
""")
while True:
	a=input(f"\033[32mKirjaston nimi@ ")
	shutil.copy(
    f"/storage/emulated/0/{a}",
    site.getsitepackages()[0] + f"{a}"
)

print("Library installed!")
