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
prev_ev = "start"

# Spelarklass
class Player():
	
	def __init__(self):
		self.__uname__ = "" # Spelarens namn som denne får ange innan början
		self.__points__ = 0 # Spelarens poäng har bäring för vilket slut spelaren får, >=[X] och spelaren "vinner"
		self.__inventory__ = []
	# Getters

	def get_uname(self):
		return self.__uname__
	def get_points(self):
		return self.__points__

	# Setters

	def add_points(self, point): # Värdet ändras med en funktion som styrs av eventets "give_points" (inte gjort ännu)
		self.__points__ += point
	def set_uname(self, uinput):
		self.__uname__ = uinput

	# Mer funktioner kan tilkomma

player = Player() # < Skapar spelarklassen

def event_picker(eid, update, err_text):
	import uibase
	global cur_ev

	event = eventbase.events[eid] # Enklare åtkomst
	
	if update: # < Styr om eventet syns på grund av ett fel (False) eller om det syns på grund av spelarens val (True)
		
		if "seen" in event: event["seen"] += 1			# < Ökar variabeln "seen" 
		
		if "forw_time" in event and isinstance(cur_ev, int):	# <| Ändrar så att tiden går 
			uibase.game.update_clock(event["forw_time"])		#  |
										#  |
		elif isinstance(cur_ev, int):					#  |
			uibase.game.update_clock(1)				#  |

	# ==| Hantering av texten som ska visas
	if ("seen" and "alt_text") in event:
		if (event["seen"] >= 1): use_text = event["alt_text"]
	
	if isinstance(err_text, str):
		use_text = (event["text"] + err_text)
	
	if not "use_text" in locals(): 
		use_text = event["text"]
	
	# ==| Uppdatering av current_ev (cur_ev) och texten	
	if "NAMN" in use_text: 
		use_text = use_text.replace("NAMN", player.get_uname()) # Ersätter alla instanser av "NAME" med spelarens namn
	prev_ev = cur_ev
	cur_ev = eid
	uibase.game.update_main_text(use_text)

def uinput_handler(uinput, k_dict, dict_level, keys, sent, vkw): # Denna funktion använder sig av en rekursiv loop för att gräva sig ner i dictionariet
	
	if keys == None:
		# Utveckla funktion för formattering av text och så
		print("Lmao")

	elif dict_level < 2:
		
		for first, second in k_dict.items():
		
			if first in (keys and uinput):
				uinput_handler(uinput, second, dict_level+1, keys, sent, first) # Kallar funktionen igen
				break

			elif first == list(k_dict)[-1]:
				error_handler(dict_level, vkw) # vkw = valid keyword | En variabel som finns specifikt för att hantera errors
				break

	else:

		for se, ne in k_dict["events"].items(): # se = Seen event, ne = Next event
			if se == sent: event_picker(ne, True, None)

def req_uinput(text):

	if "avsluta" in text: quit()

	elif cur_ev == "start": # Namn > Början
		player.set_uname(text)
		event_picker(0, False, None)
	
	else:
		get_ev_dict = eventbase.events[cur_ev]
		uinput = text.lower().split()
		if "keywords" in get_ev_dict:
			keywords = get_ev_dict["keywords"]
			uinput_handler(uinput, keywordbase.keywords, 0, keywords, cur_ev, None)
		else:
			uinput_handler(uinput, keywordbase.keywords, 0, None, cur_ev, None)

def error_handler(stage, vkw):
	import uibase

	std_struct = "\n\n\n\n\nFel: "

	match stage:

		case 0:
			event_picker(cur_ev, False, (std_struct + "Spelaren angav inte ett korrekt val i dess input. Vänligen försök igen."))

		case 1: 
			event_picker(cur_ev, False, (std_struct + f"Ett valitt andra nyckelord för '{vkw}' hittades inte i spelarens input."))
