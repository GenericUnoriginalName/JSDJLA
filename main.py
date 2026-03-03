# Importera system och OS
from sys import path

# Skriptet lägger till hela foldern som ett sökobjekt när den försöker hitta moduler
path.append("./logic")

# Importera egna moduler
import flowlogic

# Importera specifika värden
from flowlogic import player

# Lite kod bör vara här:

# Körs när skriptet körs
if __name__ == "__main__":
	uname = str(input(""" 
		Vad ska spelaren heta? 
		> """)) #
	player.set_uname(uname)
	# Ska ändras när ytterligare moduler har arbetats på mer (UI)
	print(player.get_uname(), player.get_points())
	test_input = str(input("""
			Vad vill du göra?
			>
			("gå" och "test" är valida inputs)"""))
	flowlogic.uinput_handler(test_input, None, 0)
