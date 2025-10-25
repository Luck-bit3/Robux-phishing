import subprocess
import shutil
import os

def install_jjsploit(msi_file, dll_file, install_dir):
    subprocess.run(["msiexec", "/i", msi_file, "INSTALLDIR=" + install_dir], check=True)
    shutil.copy(dll_file, install_dir)
    if os.path.exists(os.path.join(install_dir, "jjsploit.exe")):
        print("Installation réussie!")
    else:
        print("Installation échouée.")

msi_file = "jjsploit_8.16.5_x64_en-US.msi"
dll_file = "lua51.dll"
install_dir = "C:\\Program Files\\JJspoit"

install_jjsploit(msi_file, dll_file, install_dir)
