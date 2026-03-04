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

# Spelarklass
class Player():
	
	def __init__(self):
		self.__uname__ = "" # Spelarens namn som denne får ange innan början
		self.__points__ = 0 # Spelarens poäng har bäring för vilket slut spelaren får, >=[X] och spelaren "vinner"
	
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
	local_seen = eventbase.events[eid]["seen"]
	for event, value in eventbase.events[eid].items():
		match event: # < Som if-elif-else, men lite mindre
			case "text":
				# Funktion för print (eller dess like)
				print(value)
			
			case "seen":
				value += 1
			
			case "req_seen":
				if local_seen >= value:
					event_picker(eventbase.events[eid]["alt_event"])

			case "choice": # ff
				req_uinput(eventbase.events[eid]["keywords"], eid) # ff

def uinput_handler(uinput, new_dict, dict_level, kwords, sent): # SKA SKRIVAS OM
	
	if isinstance(uinput, str): # Gör om userinput till en lista där varje ord är sitt eget element
		uinput = uinput.lower().split()

	if new_dict == None: # Användbar endast i rekursivt syfte
		new_dict = keywordbase.keywords

	for first, second in new_dict.items(): 
		print(first in kwords, first in uinput)	# VARFÖR ÄR DU INTE I LISTAN HUH?!?			
		match dict_level:
			case 0:		
				if (first in kwords and uinput): 
					uinput_handler(uinput, second, 1, kwords, sent)

				elif (first not in uinput and kwords) and first == list(new_dict)[-1]:
					print("Inte en giltig input")

			case 1:
				if (first in kwords and uinput):
					uinput_handler(uinput, second, 2, kwords, sent)

				elif (first not in kwords and uinput) and first == list(new_dict)[-1]:
					print("Du kan inte göra detta")	
			
			case 2:
				if first == sent:
					event_picker(second)
				else: print("Inget valitt event")

def req_uinput(keys, sent): # Kräver input från användaren och aktiveras när den kallas från event_picker, ff

	# Denna funktionen kommer behöva arbetas på under längre tid då den inte bara ändrar saker av sig självt, men också kommer påverka andra funktioner
	
	uinput = str(input("> "))
	print(uinput, keys, sent) # Borde ge X ["gå", "test"] 0
	uinput_handler(uinput, None, 0, keys, sent)
