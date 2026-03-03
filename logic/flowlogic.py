from sys import path

# Skriptet kollar var moduler kan finnas i projektfoldern
path.append("./events")
path.append("./GUI")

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

def uinput_handler(uinput, mrcrabs, sprongebob): # Inte permanent ordval
	
	if mrcrabs == None:
		mrcrabs = keywordbase.keywords

	for first, second in mrcrabs.items(): 

		# Att göra: Som skriptet funkar nu kommer skriptet att reagra på om en viss bokstavskombination finns i input
		# I detta nu är de två nyckelorden som finns "gå" och "test" ("gå test" = giltigt)
		# Även om användaren skriver "gård" och "testkammare", kommer skriptet kalla på eventet, även om dessa ord har helt annan betydelse än "gå" och "test"
		# Möjlig fix skulle kunna vara att se om nyckelorden börjar med/ eller slutar med en bokstav extra.
		# Så, om ordet "begår" ges, även om det tekniskt sett innehåller "gå", kommer avfärdas då "be-" kommer direkt före och "-r" direkt efter

		if first in uinput and sprongebob != 1:
			uinput_handler(uinput, second, 1)
	
		elif first in uinput and sprongebob == 1:
			event_picker(second["next_event"])

		elif (first not in uinput and sprongebob != 1 and first == list(keywordbase.keywords)[-1]):
			print("Inte en giltig input")

		elif ( first not in uinput and sprongebob == 1 and first == list(mrcrabs)[-1]):
			print("Du kan inte göra detta")			
