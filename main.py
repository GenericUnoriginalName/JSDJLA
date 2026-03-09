# Importera system och OS
import os
from sys import platform
from sys import path

# Skriptet lägger till hela foldern som ett sökobjekt när den försöker hitta moduler
local_dir = os.path.dirname(__file__) # Ger filvägen till mappen som main.py befinner sig i...

match platform: # ...och använder denna sökväg till att skapa en absolut sökväg för att hitta foldern logic beroende på OS
	
	case "win32": 
		path.append(local_dir + "\logic") # < Specifikt för windows-datorer
		#path.append(local_dir + "\GUI")
	case _: 
		path.append(local_dir + "/logic")
		#path.append(local_dir + "/GUI")

# Importera egna moduler
import flowlogic

# Importera specifika värden
from flowlogic import player

# Lite kod bör vara här:

# Körs när skriptet körs
if __name__ == "__main__":
	uname = str(input(""" 
		Vad ska spelaren heta? 
		> """)) 
	player.set_uname(uname)
	# Ska ändras när ytterligare moduler har arbetats på mer (UI)
	flowlogic.event_picker(0)
