import os
from pathlib import Path
from sys import path

# Skriptet kollar var moduler kan finnas i projektfoldern oavsett OS
base_dir = str(Path(os.path.dirname(__file__)).parent)
path.append(os.path.join(base_dir, "events"))
path.append(os.path.join(base_dir, "GUI"))

# Importerar egna moduler:
import eventbase
import keywordbase
# import uibase är i de enskilda funktionerna, annars funkar det inte för att uibase behöver funktioner/värden från flowlogic och vice versa
# Finns det bättre sätt och handera detta? Absolut
# Vill jag fixa det när det bara är en dag till inlämning? Näpp

cur_ev = "start" # cur_ev = current event. Det nuvarande eventet som visas
tidskrav = 0 # Efter fyra event ska tiden gå fram en timma, annars kommer spelet dras ut något onödigt

def shutdown(): # Enkel funktion för att avsluta programmet
	import uibase

	uibase.arcade.exit()

# Spelarklass
class Player():
	# Player håller endast långlivad spelarstatus.
	
	def __init__(self):
		self._uname = "" # Spelarens namn som denne får ange innan början
		self._points = 0 # Spelarens poäng har bäring för vilket slut spelaren får, >=4 och spelaren "vinner"
		self._inventory = [] # Vad spelaren har på sig. Är krav för vissa event

	# Getters

	def get_uname(self): # get username
		return self._uname
	
	def get_points(self):
		return self._points
	
	def get_inv(self): # get inventory
		return self._inventory

	# Setters

	def add_points(self, point):
		self._points += point

	def set_uname(self, uinput): # set username
		self._uname = uinput

	def add_toinv(self, item): # add to inventory
		import uibase

		self._inventory.append(item)
		uibase.game.add_side_text(item)
	
	def rem_frinv(self, item): # remove from inventory
		import uibase

		self._inventory.remove(item)
		uibase.game.remove_side_text(item)


player = Player() # Skapar spelarklassen

def event_handler(eid, update, return_text, error_text, pickup): # Steg 3/3 i logiken. Visar och uppdaterar event efter behov
	import uibase # Importerar uibase
	
	# Variabler som ska ändras i funktionen
	global tidskrav
	global cur_ev 

	clock = uibase.clock_time # Gör till en lokal variabel

	if clock >= 22 and cur_ev != 997: 
		eid = 997 # Om klockan är 22 eller mer ska det första av sluteventen tvångsaktiveras
		update = False # Eventet ska heller inte uppdatera några värden
	
	if cur_ev == 9: # Om spelaren befinner sig i tentasalen ska logiken se om hen fått U eller G och uppdaterar sedan eid till rätt event
		if player.get_points() >= 4:
			eid = "end3"

	event = eventbase.events[eid] # Enklare åtkomst av eventet
	
	if update: # Om eventet ska uppdatera olika värden gå görs det här
		
		if "give_point" in event: # Lägger till spelarens interna poäng
			player.add_points(event["give_point"])

		if "seen" in event: # Om spelaren sett eventet ska denna gå upp med en
			event["seen"] += 1				

		if (("forw_time" in event and isinstance(cur_ev, int)) # Uppdaterar tiden
	  	or cur_ev == 997):
			
			if clock < 22 or eid == "end1": # Om klockan är mindre än 22 eller cur_ev är slutet där spelaren försovit sig ska tiden uppdateras med en variabel i eventet.
				uibase.game.update_clock(event["forw_time"])

			elif clock >= 22: # Om klockan är mer eller lika med 22 ska det bli morgon (7)
				match clock:
					case 22:
						uibase.game.update_clock(9)

					case 23: 
						uibase.game.update_clock(8)
          
		elif tidskrav == 3:	# Om eventet är efter tre event som inte ändrat tiden kommer den öka tiden med 1
				uibase.game.update_clock(1)
				tidskrav = 0

		else: # Annars ska tidskrav ökas med en utan att tiden ökar
				tidskrav += 1

		if isinstance(pickup, str) and "items" in event: # Om spelaren plockat upp någonting ska detta visas i spelarens inventory
			event["items"].remove(pickup)
			player.add_toinv(pickup)

		if "remove_item" in event: # Om eventet vill ta bort någonting från spelaren, gör den det här
			player.rem_frinv(event["remove_item"])
	
	if "keywords" in event: # Om eventet inte är ett "återvändsgräns"-event, ska den uppdatera texten och cur_ev
		cur_ev = eid
		uibase.game.update_main_text(formatter(event, return_text, error_text, pickup))

	else: event_handler(cur_ev, True, formatter(event, return_text, error_text, pickup), None, None)
		

def uinput_handler(uinput, k_dict, dict_level, keys, sent, vkw): # Steg 2/3 i logiken. Denna funktion använder sig av en rekursiv loop för att gräva sig ner i dictionariet
	
	if dict_level < 2: # Kollar om vi är i steg 0 eller 1 i dictionariet.
		event = eventbase.events[cur_ev]
		
		if "ta" in uinput and "items" in event: # Om spelaren tar upp ett item, tar detta förtur på loopen
			get_item(uinput, k_dict["ta"], event)

		elif "ta" in uinput and "items" not in event:
			error_handler("noitem", None)

		else:
			for first, second in k_dict.items():
			
				if first in (keys and uinput):

					uinput_handler(uinput, second, dict_level+1, keys, sent, first) # Kallar funktionen igen (inget item)
					break

				elif first == list(k_dict)[-1]:
					error_handler(dict_level, vkw) # vkw = valid keyword | En variabel som finns specifikt för att hantera errors
					break

	else: # Annars kollar den vilket event som nyckelorden kallar på baserat på cur_ev
			
		for se, ne in k_dict["events"].items(): # se = Seen event, ne = Next event
			if se == sent:
				event = eventbase.events[ne]
				if "krav" in event:
					if event["krav"] in player.get_inv(): 
						event_handler(ne, True, None, None, None)

					elif event["krav"] not in player.get_inv():
						error_handler("donthave", event["krav"])

					break

				else:
					event_handler(ne, True, None, None, None)
					break

def req_uinput(text): # Steg 1/3 i logiken. Tar in spelarens input från uibase för att sedan kolla över och eventuellt skicka vidare till uinput_handler

	if "avsluta" in text: shutdown() # Om spelaren vill avsluta kommer detta tas före allt annat

	elif ((isinstance(cur_ev, str) and "end" in cur_ev) 
	   	and "avsluta" not in text): # Om spelet är slut och spelaren inte skrivit "avsluta" blir hen påmind att spelet är slut

		error_handler('end', None)

	elif cur_ev == "start": # Namn > Början
		player.set_uname(text)
		event_handler(0, True, None, None, None)
	
	else:
		uinput = text.lower().split() # Delar upp vad spelaren skrivit för att det ska bli flexibelt med vad hen skriver. Så länge rätt nyckelord är med är det giltigt.
		keywords = eventbase.events[cur_ev]["keywords"]
		uinput_handler(uinput, keywordbase.keywords, 0, keywords, cur_ev, None)
		

def error_handler(stage, vkw): # Hanterar fel som uppstått och skickar dessa att hanteras

	std_struct = "\n\n\nFel: "

	match stage:

		case 'end':
			event_handler(cur_ev, False, None, (std_struct + "Spelet är slut. Vänligen skriv 'avsluta' för att avsluta spelet."), None)

		case "noitem":
			event_handler(cur_ev, False, None, (std_struct + "Det finns inga saker att ta upp i rummet."), None)

		case "donthave":
			if vkw == "plånbok":
				event_handler(cur_ev, False, None, (std_struct + "Du känner efter i fickan och inser att du glömt plånboken hemma. Bartendern blänger surt på dig."), None)
			else:
				event_handler(cur_ev, False, None, (std_struct + f"Spelaren har inte \"{vkw}\" som behövs för att gå vidare med sitt val."), None)

		case "itemnoexist":
			event_handler(cur_ev, False, None, (std_struct + "Spelaren försökte ta någonting som inte finns i rummet. Stavfel kanske?"), None)

		case 0:
			event_handler(cur_ev, False, None, (std_struct + "Spelaren angav inte ett korrekt val i dess input. Vänligen försök igen."), None)

		case 1: 
			event_handler(cur_ev, False, None, (std_struct + f"Ett valitt andra nyckelord för '{vkw}' hittades inte i spelarens input."), None)

def formatter(event, return_text, error_text, pickup): # Formatterar texten som ska visas med allt som borde visas

	use_text = ""
	indent = "\n\n"
	
	if isinstance(pickup, str):
		use_text += f"Du tog upp: {pickup}!"+indent
	
	if isinstance(return_text, str):
		use_text += return_text+indent
	
	if ("seen" and "alt_text" in event and event["seen"] > 1):
		use_text += event["alt_text"]+indent
	else:
		use_text += event["text"]+indent
	
	if "items" in event: 
		if len(event["items"]) != 0:
			use_text += "Här kan du ta:"
			for item in event["items"]:
				use_text += f"\n- {item}"

	if "keywords" in event:
		use_text += indent+"Här kan du:"
		for väg in event["vägar"]:
			use_text += f"\n- {väg}"

	if isinstance(error_text, str): 
		use_text += error_text
	
	return use_text

def get_item(uinput, itemlist, event): # Liten funktion som hanterar items
	
	for i in itemlist:

		if i in uinput and i in event["items"]:
			event_handler(cur_ev, True, None, None, i)
			break

		elif i == itemlist[-1]:
			error_handler("itemnoexist", None)
			break