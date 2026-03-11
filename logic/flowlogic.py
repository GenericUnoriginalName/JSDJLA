import os
from pathlib import Path
from sys import platform
from sys import path

# Skriptet kollar var moduler kan finnas i projektfoldern
base_dir = str(Path(os.path.dirname(__file__)).parent)

match platform:

	case "win32":
		path.append(base_dir + "\events")
		path.append(base_dir + "\GUI")
	
	case _:
		path.append(base_dir + "/events")
		path.append(base_dir + "/GUI")

# Egna moduler:
import eventbase
import keywordbase
# Importera andra moduler
import time

cur_ev = "start"

# Spelarklass
class Player():
	
	def __init__(self):
		self.__uname__ = "" # Spelarens namn som denne får ange innan början
		self.__points__ = 0 # Spelarens poäng har bäring för vilket slut spelaren får, >=[X] och spelaren "vinner"
		self.current_room = None
		self.inventory = []
	# Getters

	def get_uname(self):
		return self.__uname__
	def get_points(self):
		return self.__points__

	# Setters

	def add_points(self): # Värdet kan bara öka med 1 för varje event som ger poäng (kan ändras)
		self.__points__ += 1
	def set_uname(self, uinput):
		self.__uname__ = uinput

	# Mer funktioner kan tilkomma

player = Player() # < Skapar spelarklassen

def event_picker(eid):
	import uibase
	global cur_ev

	event = eventbase.events[eid] # Enklare åtkomst	
	if ("seen" and "alt_text") in event.items():
		if (event["seen"] >= 1): use_text = event["alt_text"]

	else: use_text = event["text"]

	# Fixa klockfunktion	
	if "NAMN" in use_text: 
		use_text = use_text.replace("NAMN", player.get_uname()) # Ersätter alla instanser av "NAME" med spelarens namn
	cur_ev = eid
	uibase.game.update_main_text(use_text)

def uinput_handler(uinput, k_dict, dict_level, keys, sent): # SKA SKRIVAS OM

	if dict_level < 2:
		
		for first, second in k_dict.items():
			
			if first in (keys and uinput):
				uinput_handler(uinput, second, dict_level+1, keys, sent) # Kallar eventet igen

			elif first == list(k_dict)[-1]:
				print("Du kan inte göra detta") # Primitivt felmeddelande, ska nog ändras framöver
	
	else:

		for se, ne in k_dict["events"].items(): # se = Seen event, ne = Next event
			if se == sent: event_picker(ne)

def req_uinput(text): # Kräver input från användaren och aktiveras när den kallas från event_picker, ff
	# Denna funktionen kommer behöva arbetas på under längre tid då den inte bara ändrar saker av sig självt, men också kommer påverka andra funktioner

	if cur_ev == "start": # Namn > Början
		player.set_uname(text)
		event_picker(0)
	else:
		uinput = text.split()
		keywords = eventbase.events[cur_ev]["keywords"]
		uinput_handler(uinput, keywordbase.keywords, 0, keywords, cur_ev)
