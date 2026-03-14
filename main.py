# Importera system och OS
import os
from sys import path

# Skriptet lägger till hela foldern som ett sökobjekt när den försöker hitta moduler
local_dir = os.path.dirname(__file__) # Ger filvägen till mappen som main.py befinner sig i...
path.append(os.path.join(local_dir, "logic"))
path.append(os.path.join(local_dir, "GUI"))

# Importera egna moduler
import flowlogic

# Importera specifika värden
from flowlogic import player
from uibase import start

# Lite kod bör vara här:

# Körs när skriptet körs
if __name__ == "__main__":
	start()
