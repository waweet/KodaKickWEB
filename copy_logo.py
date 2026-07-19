import shutil
import os

src1 = "../Logo KodaKick_samologo.png"
dst1 = "logo_samologo.png"

src2 = "../Logo KodaKick.png"
dst2 = "logo_full.png"

print("Current directory:", os.getcwd())
print("Parent directory contents:", os.listdir(".."))

try:
    shutil.copy(src1, dst1)
    shutil.copy(src2, dst2)
    print("SUCCESS: Logo files copied successfully!")
except Exception as e:
    print("ERROR copying files:", e)
