# Importera systemet i helhet (jk)
from sys import platform as OS
from sys import path

# Skriptet kollar var moduler kan finnas
if OS == "win32":
	path.append("..\GUI")
	path.append("..\events")
else: 
	path.append("../GUI")
	path.append("../events")

# Importera moduler
import time
