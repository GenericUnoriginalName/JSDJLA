# Importera system och OS
from sys import platform as OS
from sys import path

# Skriptet kollar efter logiken. Hittar den förhoppningsvis
if OS == "win32": path.append(".\logic") # Speciell kod för windows
else: path.append("./logic")

# Importera moduler
import flowlogic

# Lite kod bör vara här:

# Körs när skriptet körs
if __name__ == "__main__":
	print(OS)
	# Mer kod :D
