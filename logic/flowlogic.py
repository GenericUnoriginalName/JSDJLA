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

cur_ev = "start"
prev_ev = "start"
tidskrav = 0 # Efter tre event ska tiden gå fram en timma, annars kommer spelet dras ut något onödigt

# Spelarklass
class Player():
	
	def __init__(self):
		self.__uname__ = "" # Spelarens namn som denne får ange innan början
		self.__points__ = 0 # Spelarens poäng har bäring för vilket slut spelaren får, >=[X] och spelaren "vinner"
		self.__inventory__ = [] # Vad spelaren har på sig. Är krav för vissa event
	# Getters

	def get_uname(self):
		return self.__uname__
	def get_points(self):
		return self.__points__
	def get_inv(self):
		return self.__inventory__

	# Setters

	def add_points(self, point): 
		self.__points__ += point
	def set_uname(self, uinput):
		self.__uname__ = uinput
	def add_toinv(self, item):
		self.__inventory__.append(item)
	def rem_frinv(self, item):
		self.__inventory__.pop(item)

player = Player() # Skapar spelarklassen

def event_handler(eid, update, return_text, error_text, pickup): #
	import uibase
	global tidskrav
	global cur_ev

	event = eventbase.events[eid] # Enklare åtkomst
	
	if update: # Om eventet ska uppdatera olika värden gå görs det här
		
		if "seen" in event: event["seen"] += 1			# <| Ökar variabeln "seen" 

		if "forw_time" in event and isinstance(cur_ev, int):	# <| Om eventet har en tidsökande variabel kommer tiden ökas med det värdet
			uibase.game.update_clock(event["forw_time"])	#  |
				
		elif tidskrav == 3:					# <| Om eventet är efter tre event som inte ändrat tiden kommer den öka tiden med 1
			uibase.game.update_clock(1)			#  | 
			tidskrav = 0					#  |

		else:							# <| Annars ska tidskrav ökas med en utan att tiden ökar
			tidskrav += 1					#  |
	
	if isinstance(return_text, str): use_text = return_text+"\n\n"
	else: use_text = ""

	if ("seen" and "alt_text") in event and (event["seen"] > 1):
		use_text += event["alt_text"]
	
	else: use_text += event["text"]

	if "items" in event:
		if len(event["items"]) != 0:
			use_text += "\n\nHär finns:"
			for i in event["items"]:
				use_text += f"\n- {i}"
	
	if "keywords" in event and cur_ev != 'end':
		use_text += "\n\nHär kan du:"
		for i in event["vägar"]:
			use_text += f"\n- {i}"
		if isinstance(error_text, str): use_text += error_text
		cur_ev = eid
		uibase.game.update_main_text(use_text)

	elif cur_ev == 'end':
		if isinstance(error_text, str): use_text += error_text
		uibase.game.update_main_text(use_text)

	else: event_handler(cur_ev, True, use_text, None, None)
		

def uinput_handler(uinput, k_dict, dict_level, keys, sent, vkw): # Denna funktion använder sig av en rekursiv loop för att gräva sig ner i dictionariet
	
	if dict_level < 2:
		
		for first, second in k_dict.items():
		
			if first in (keys and uinput):
				uinput_handler(uinput, second, dict_level+1, keys, sent, first) # Kallar funktionen igen
				break

			elif first == list(k_dict)[-1]:
				error_handler(dict_level, vkw) # vkw = valid keyword | En variabel som finns specifikt för att hantera errors
				break

	else:

		for se, ne in k_dict["events"].items(): # se = Seen event, ne = Next event
			if se == sent: event_handler(ne, True, None, None, None)
			break

def req_uinput(text):

	if "avsluta" in text: quit()

	elif cur_ev == "end" and "avsluta" not in text:
		error_handler('end', None)

	elif cur_ev == "start": # Namn > Början
		player.set_uname(text)
		event_handler(0, True, None, None, None)
	
	else:
		get_ev_dict = eventbase.events[cur_ev]
		uinput = text.lower().split()
		if "keywords" in get_ev_dict:
			keywords = get_ev_dict["keywords"]
			uinput_handler(uinput, keywordbase.keywords, 0, keywords, cur_ev, None)
		else:
			uinput_handler(uinput, keywordbase.keywords, 0, None, cur_ev, None)

def error_handler(stage, vkw):

	std_struct = "\n\n\nFel: "

	match stage:

		case 'end':
			event_handler(cur_ev, False, None, (std_struct + "Spelet är slut. Vänligen skriv 'avsluta' för att avsluta spelet."), None)
		case 0:
			event_handler(cur_ev, False, None, (std_struct + "Spelaren angav inte ett korrekt val i dess input. Vänligen försök igen."), None)

		case 1: 
			event_handler(cur_ev, False, None, (std_struct + f"Ett valitt andra nyckelord för '{vkw}' hittades inte i spelarens input."), None)