import os
from pathlib import Path
from sys import path

# flowlogic.py är spelets centrala flödesmotor.
# Den ansvarar för att:
# 1) tolka spelarens textkommandon,
# 2) byta mellan events/rum,
# 3) hantera interaktioner (choices, items, krav),
# 4) uppdatera UI-text och klocka via uibase.

# Skriptet kollar var moduler kan finnas i projektfoldern
base_dir = str(Path(os.path.dirname(__file__)).parent)
path.append(os.path.join(base_dir, "events"))
path.append(os.path.join(base_dir, "GUI"))

# Egna moduler:
import eventbase
import keywordbase

cur_ev = "start"
# Håller reda på om spelaren precis har valt ett objekt som nu väntar på ett uppföljande val.
# Exempel: "använd dator" sätter denna till "dator", och nästa input förväntas då vara
# ett av valen under datorns "choices", som "plugga" eller "brainrot".
waiting_for_choice = None
game_over = False

# Spelarklass
class Player():
	# Player håller endast långlivad spelarstatus.
	
	def __init__(self):
		self.__uname__ = "" # Spelarens namn som denne får ange innan början
		self.__points__ = 0 # Spelarens poäng har bäring för vilket slut spelaren får, >=[X] och spelaren "vinner"
		self.inventory = []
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

def shutdown_game():
	# Viktigt: använd inte quit()/sys.exit() här.
	# De kastar SystemExit, vilket kan bubbla upp från tangentbords-callbacken
	# (Win32/pyglet) och ge "Exception ignored while calling ctypes callback function".
	# Vi stänger i stället fönstret och avslutar event-loopen kontrollerat.
	try:
		import uibase
		window = getattr(uibase, "GameWindow", None)
		if window is not None:
			window.close()
	except Exception:
		pass

	try:
		import pyglet
		pyglet.app.exit()
	except Exception:
		pass

def get_exam_result_text():
	# Slutresultatet avgörs av spelarens poäng när tentasalen nås.
	points = player.get_points()
	if points >= 4:
		return f"\n\nResultat: GODKÄND. Du klarar tentan med {points} poäng.\nSpelet är slut. Skriv 'avsluta' för att stänga."
	return f"\n\nResultat: UNDERKÄND. Du klarar inte tentan och får {points} poäng.\nSpelet är slut. Skriv 'avsluta' för att stänga."

def get_available_interactables(event):
	# Returnerar endast interactables som är synliga/tillåtna just nu.
	# Exempel: om ett objekt kräver ett item i inventory filtreras det bort tills spelaren har itemet.
	available_interactables = {}

	for name, interactable in event.get("interactables", {}).items():
		required_item = interactable.get("requires_item")
		if required_item and required_item not in player.inventory:
			continue
		available_interactables[name] = interactable

	return available_interactables

def strip_manual_exit_text(text):
	# Tar bort hårdkodad "Utgångar:"-rad ur eventdata-text.
	# Vi bygger utgångslistan dynamiskt från event["exits"] för konsekvent format överallt.
	if "\n\nUtgångar:" in text:
		return text.split("\n\nUtgångar:", 1)[0]
	return text

def format_exit_details(event):
	# Bygger en enhetlig lista över utgångar med både kommando och målrumsnamn,
	# t.ex. "gå norr -> Hallen".
	exit_lines = []

	for direction, target_event_id in event.get("exits", {}).items():
		target_name = eventbase.events[target_event_id]["name"]
		exit_lines.append(f"gå {direction} -> {target_name}")

	if not exit_lines:
		return ""

	return "Utgångar: " + ", ".join(exit_lines)

def format_event_details(event):
	# Bygger den "hjälpsektion" som visas under rumstexten:
	# - utgångar,
	# - interactables,
	# - items i rummet.
	sections = []

	exit_details = format_exit_details(event)
	if exit_details:
		sections.append(exit_details)

	interactables = list(get_available_interactables(event).keys())
	if interactables:
		interactable_commands = ", ".join(f"använd {name}" for name in interactables)
		sections.append(f"Du kan interagera med: {', '.join(interactables)}\nKommandon: {interactable_commands}")

	items = event.get("items", [])
	if items:
		item_commands = ", ".join(f"ta {name}" for name in items)
		sections.append(f"Du ser följande items: {', '.join(items)}\nKommandon: {item_commands}")

	if not sections:
		return ""

	return "\n\n" + "\n\n".join(sections)

def format_event_text(event, base_text):
	# Kombinerar narrativ text + dynamiska detaljsektioner.
	return strip_manual_exit_text(base_text) + format_event_details(event)

def get_event_overview_text(event):
	# Hämtar rätt bastext för "översiktsvisning":
	# alt_text om rummet redan setts, annars ordinarie text.
	base_text = event["alt_text"] if "alt_text" in event else event["text"]
	return format_event_text(event, base_text)

def format_action_result(action_text, event):
	# Standardiserad respons efter en handling:
	# handlingens resultat + tydlig återgång till aktuell rumsöversikt.
	return f"{action_text}\n\nVad gör du nu?\n\n{get_event_overview_text(event)}"

def format_interactable_text(interactable):
	# Formaterar prompt för interactables med choices.
	# Om ett val har item-krav som saknas markeras det direkt i UI för bättre guidning.
	text = interactable["text"]

	if "choices" not in interactable:
		return text

	choices = list(interactable["choices"].keys())
	choices_labels = []
	for choice_name, choice_data in interactable["choices"].items():
		required_item = choice_data.get("requires_item")
		if required_item and required_item not in player.inventory:
			choices_labels.append(f"{choice_name} (kräver {required_item})")
		else:
			choices_labels.append(choice_name)

	choices_text = ", ".join(choices_labels)
	command_hint = f"Skriv bara valet, till exempel '{choices[0]}'."
	return f"{text}\n\nMöjliga val: {choices_text}\n{command_hint}"

def has_available_choice(interactable):
	# Snabb kontroll: finns minst ett val som är tillgängligt med nuvarande inventory?
	# Används för att undvika att spelaren fastnar i choice-läge utan möjliga val.
	for choice_data in interactable.get("choices", {}).values():
		required_item = choice_data.get("requires_item")
		if not required_item or required_item in player.inventory:
			return True
	return False

def reveal_event_items(event, interactable):
	# Vissa interactables "avslöjar" items i rummet (t.ex. kylskåp -> energidryck).
	# Här läggs dessa in i event["items"] om de inte redan finns och inte redan bärs av spelaren.
	for item in interactable.get("reveal_items", []):
		if item not in event["items"] and item not in player.inventory:
			event["items"].append(item)

def run_interactable(interactable_name):
	# Kör en enkel interactable utan choices i ett steg:
	# - applicera reveal/give_points/consume_item/forw_time i samma ordning varje gång,
	# - visa resultat + uppdaterad rumsöversikt.
	global game_over
	import uibase

	event = eventbase.events[cur_ev]
	inter = get_available_interactables(event)[interactable_name]
	text = inter["text"]
	reveal_event_items(event, inter)
	if "give_points" in inter:
		player.add_points(inter["give_points"])
	if inter.get("consume_item"):
		required_item = inter.get("requires_item")
		if required_item in player.inventory:
			player.inventory.remove(required_item)
			uibase.game.update_inventory(player.inventory)
	if "forw_time" in inter:
		uibase.game.update_clock(inter["forw_time"])
	if inter.get("end_game"):
		game_over = True
		uibase.game.update_main_text(text + get_exam_result_text())
		return
	uibase.game.update_main_text(format_action_result(text, event))

def handle_choice(choice):
	global waiting_for_choice, cur_ev, game_over
	import uibase
	# Hanterar andra steget i ett choice-flöde.
	# waiting_for_choice håller vilket objekt som är "öppet" just nu.
	# Flödet här är:
	# 1) slå upp aktivt interactable,
	# 2) validera spelarens choice,
	# 3) applicera bieffekter,
	# 4) nollställ waiting_for_choice när choice-läget är klart.

	# När ett interactable redan har valts i req_uinput läses det upp här från aktuellt rum.
	# waiting_for_choice innehåller namnet på objektet, så vi kan slå upp rätt dictionary
	# under eventets "interactables" utan att spelaren behöver skriva hela kommandot igen.
	event = eventbase.events[cur_ev]
	inter = get_available_interactables(event)[waiting_for_choice]
	choice = choice.strip().lower()

	# Interactables med "choices" fungerar som ett extra beslutsträd. Om spelaren skrev ett
	# giltigt val hämtas texten för just det valet, och eventuella bieffekter appliceras direkt.
	if "choices" in inter:
		if choice in inter["choices"]:
			ch = inter["choices"][choice]
			# Om valet kräver item som saknas avbryts choice-läget och spelaren
			# återförs till rumsöversikten för att kunna välja annan väg.
			required_item = ch.get("requires_item")
			if required_item and required_item not in player.inventory:
				waiting_for_choice = None
				uibase.game.update_main_text(format_action_result(f"Du behöver {required_item} för att välja '{choice}'.", event))
				return

			text = ch["text"]

		# give_points och forw_time är valfria nycklar i eventbase. Här läses de av bara om de finns,
		# så samma funktion kan hantera både enkla val och val som påverkar spelets tillstånd.
			if "give_points" in ch:
				player.add_points(ch["give_points"])
			if ch.get("consume_item"):
				required_item = ch.get("requires_item")
				if required_item in player.inventory:
					player.inventory.remove(required_item)
					uibase.game.update_inventory(player.inventory)
			if "forw_time" in ch:
				uibase.game.update_clock(ch["forw_time"])
			# Engångsval tas bort efter användning, så de inte kan upprepas.
			if ch.get("one_time"):
				del inter["choices"][choice]
			if ch.get("end_game"):
				game_over = True
				uibase.game.update_main_text(text + get_exam_result_text())
				waiting_for_choice = None
				return
			uibase.game.update_main_text(format_action_result(text, event))
			waiting_for_choice = None
		else:
			# Ogiltigt choicesvar: stanna i choice-läget men visa prompten igen.
			prompt_text = format_interactable_text(inter)
			uibase.game.update_main_text(f"Ogiltigt val.\n\n{prompt_text}")

		return

	# Vissa interactables har ingen choices-dictionary utan bara en direkt effekt, som sängen.
	# Då körs objektets text och eventuell tidsförflyttning direkt här.
	if "text" in inter:
		run_interactable(waiting_for_choice)
	else:
		uibase.game.update_main_text("Ogiltigt val.")

	# Efter att ett val har hanterats nollställs vänteläget, så nästa input tolkas normalt igen.
	waiting_for_choice = None

def event_picker(eid, update, err_text):
	import uibase
	global cur_ev
	# Central funktion för att byta/visa event.
	# update=True betyder att eventet visas som följd av ett val (inte bara felvisning).
	# update=False används när vi vill visa nuvarande rum igen, t.ex. efter felinput.

	event = eventbase.events[eid] # Enklare åtkomst
	seen_before = event.get("seen", 0)
	
	if update: # < Styr om eventet syns på grund av ett fel (False) eller om det syns på grund av spelarens val (True)
		
		if "seen" in event: event["seen"] += 1			# < Ökar variabeln "seen" 
		
		if "forw_time" in event and isinstance(cur_ev, int):	# <| Ändrar så att tiden går 
			uibase.game.update_clock(event["forw_time"])		#  |
										#  |

	# ==| Hantering av texten som ska visas
	# Viktigt: beslut om alt_text baseras på seen_before (värdet innan eventuell inkrementering)
	# så att första besöket alltid visar full text.
	# Annars kan första inträdet felaktigt klassas som "återbesök".
	if "seen" in event and "alt_text" in event and seen_before >= 1:
		use_text = event["alt_text"]
	
	elif isinstance(err_text, str):
		use_text = (event["text"] + err_text)
	
	else: 
		use_text = event["text"]
	
	# ==| Uppdatering av current_ev (cur_ev) och texten	
	if "NAMN" in use_text: 
		use_text = use_text.replace("NAMN", player.get_uname()) # Ersätter alla instanser av "NAME" med spelarens namn
	cur_ev = eid
	uibase.game.update_main_text(format_event_text(event, use_text))

def uinput_handler(uinput, k_dict, dict_level, keys, sent, vkw): # Denna funktion använder sig av en rekursiv loop för att gräva sig ner i dictionariet
	# Rekursiv matchning mot keywordbase i två nivåer:
	# nivå 0: verb (gå/använd/...)
	# nivå 1: riktning/objekt
	# nivå 2: events-tabell för övergång till nästa event.
	# Exempel: "gå norr" -> matcha "gå" på nivå 0, "norr" på nivå 1,
	# slå sedan upp övergången i k_dict["events"].
	if dict_level < 2:
		for first, second in k_dict.items():
			if dict_level == 0 and first in keys and first in uinput:
				if uinput_handler(uinput, second, dict_level+1, keys, sent, first):
					return True
			elif dict_level > 0 and first in uinput:
				if uinput_handler(uinput, second, dict_level+1, keys, sent, first):
					return True

		error_handler(dict_level, vkw) # vkw = valid keyword | En variabel som finns specifikt för att hantera errors
		return False

	for se, ne in k_dict["events"].items(): # se = Seen event, ne = Next event
		if se == sent:
			event_picker(ne, True, None)
			return True

	error_handler(dict_level-1, vkw)
	return False

def req_uinput(text):
	global game_over
	# req_uinput är enda inpasseringen för spelartext från UI:t.
	# Prioriteten nedan är viktig för korrekt beteende och bör inte ändras lättvindigt.

	if game_over:
		if "avsluta" in text:
			# När spelet redan är slut tillåter vi endast ett säkert avslut.
			shutdown_game()
			return
		import uibase
		uibase.game.update_main_text("Spelet är redan slut. Skriv 'avsluta' för att stänga.")
		return

	# Huvud-ingång för all användartext från UI.
	# Ordningsprincip:
	# 1) globala specialfall (avsluta/start),
	# 2) väntande choice-svar,
	# 3) direktkommandon (titta/använd/öppna/ta),
	# 4) fallback till keyword-rörelse.
	# Poängen med ordningen: ett aktivt choice-läge ska ta nästa input före vanliga kommandon.

	if "avsluta" in text:
		# Globalt avslut fungerar alltid och använder samma säkra stängning.
		shutdown_game()
		return

	elif cur_ev == "start": # Namn > Början
		player.set_uname(text)
		event_picker(0, False, None)
	
	else:
		global waiting_for_choice
		event = eventbase.events[cur_ev]
		available_interactables = get_available_interactables(event)
		# Om spelaren redan har öppnat ett interactable med flera val ska nästa input inte tolkas
		# som ett vanligt kommando som "gå norr", utan som ett svar inne i interactablets choices.
		if waiting_for_choice:
			handle_choice(text)
		else:
			uinput = text.split()
			if len(uinput) == 1 and uinput[0] == "titta":
				import uibase
				uibase.game.update_main_text(get_event_overview_text(event))
			# "använd <objekt>" och "öppna <objekt>" startar en interactable-sekvens. Vi sparar objektets namn i
			# waiting_for_choice och visar prompten från eventbase, t.ex. "Vad vill du göra med datorn?".
			elif len(uinput) >= 2 and uinput[0] in ["använd", "öppna"] and uinput[1] in available_interactables:
				interactable_name = uinput[1]
				inter = available_interactables[interactable_name]
				if "choices" in inter:
					# Gå bara in i choice-läge om minst ett val är möjligt nu.
					if has_available_choice(inter):
						waiting_for_choice = interactable_name
						import uibase
						uibase.game.update_main_text(format_interactable_text(inter))
					else:
						import uibase
						uibase.game.update_main_text(format_action_result("Du behöver plånbok för att kunna göra något vid baren.", event))
				else:
					run_interactable(interactable_name)
			# "ta <föremål>" hanteras separat från keywordbase eftersom detta inte byter rum.
			# Föremålet läggs i spelarens inventory, tas bort från rummets item-lista och skrivs ut i UI:t.
			elif len(uinput) >= 2 and uinput[0] == "ta" and uinput[1] in eventbase.events[cur_ev]["items"]:
				item = uinput[1]
				player.inventory.append(item)
				event["items"].remove(item)
				import uibase
				uibase.game.update_main_text(format_action_result(f"Du tog {item}.", event))
				uibase.game.add_side_text(item)
			else:
				# Alla övriga kommandon skickas vidare till den gamla keyword-logiken, som fortfarande
				# används för rörelse mellan rum via keywordbase.
				keywords = event["keywords"]
				uinput_handler(uinput, keywordbase.keywords, 0, keywords, cur_ev, None)

def error_handler(stage, vkw):
	import uibase
	# Samlad feltext för misslyckad keyword-matchning i rekursionsstegen.

	std_struct = "\n\n\n\n\nFel: "

	match stage:

		case 0:
			event_picker(cur_ev, False, (std_struct + "Spelaren angav inte ett korrekt val i dess input. Vänligen försök igen."))

		case 1: 
			event_picker(cur_ev, False, (std_struct + f"Ett valitt andra nyckelord för '{vkw}' hittades inte i spelarens input."))
