# Struktur för denna fil (It just works)
# events = { Dictionary
#	
# 	0:{ Första eventet (det första man ser efter "start"), leder in i dictionary 2
#
#		"text": "placeholder", < Text (str), NAMN används där spelarens namn ska användas
#
#		"alt_text": "placeholder", < Om eventet setts en gång redan, ska denna text visas istället.
#		Ex. Spelaren går från rum1 till rum2, om spelaren sedan återvänder till rum1 behöver spelaren bara kortfattat veta dess val och var den är
#		("Du återvänder till rum1. Du kan:..." istället för "rum1 är stort, halvätna chips finns utspridda på golvet och...")
#
#       "seen": 0, < Hur många gånger eventet har setts och kan uteslutas om eventet inte har "alt_text"
#
#		"keywords": ["gå", "använd"], < Varje event kommer inkludera val, därför ska eventet ge en lista på nyckelord som finns i "keywordbase.py"
#		Om "keywords" inte är med kommer eventet hanteras som en återvändsgränd. Exempelvis:
#       Sovrummet <-> Dator > Plugga (Plugga har inga keywords för att gå vidare, så spelaren återvänder till datorn när den pluggat klart)
#
#       "vägar": ["Gå norr (placeholder)"] < Kommer användas för att visa spelarens val under ett event
#
#		"items": ["Sak"], < Finns det items här? Läg till de här
#
#		"forw_time": x, < Likt "give_point" kan detta element uteslutas om eventet inte tar => 2 timmar
#
#       "give_point": x, < Likt "forw_time" kan detta element uteslutas om eventet inte ska ge poäng
#
#       "krav": "", < Om eventet har ett krav (att spelaren ska ha plåånboken för att gå in på baren) ska "plånbok" skrivas här
#
#		"remove_item": "" < om eventet ska ta bort någonting från spelaren
#
# 	},
# }
# Väldigt viktigt att fortsätta på samma sätt, annars fungerar inte logiken

# Schemaöversikt för events/interactables:
# - Event (obligatoriskt): name, text, keywords, exits, items, interactables
# - Event (valfritt): alt_text, seen, forw_time
# - Interactable (obligatoriskt): text
# - Interactable (valfritt): choices, reveal_items, give_points, forw_time, end_game,
#   requires_item, consume_item
# - Choice (obligatoriskt): text
# - Choice (valfritt): give_points, forw_time, requires_item, consume_item, one_time, end_game

events = {

    0: {  # Sovrummet
        "text": "Ditt lilla sovrum är stökigt men hemtrevligt. En obäddad säng står i mitten och bredvid den ligger kurslitteratur i kognitionsvetenskap staplad i ett hotfullt torn. På skrivbordet står en dator omgiven av kaffekoppar från tidigare panikpluggsessioner.",
        "alt_text": "Du är i ditt sovrum. Sängen lockar, men datorn påminner om tentan.",
        "seen": 0,
        "keywords": ["gå", "använd"],
        "vägar": ["Gå norr (Hallen)", "Använd dator", "Gå och vila"]
    },

    1: {  # Hallen
        "text": "Hallen är smal och fylld av skor, jackor och en ryggsäck som du antagligen borde ha packat inför tentan. På en liten hylla vid dörren ligger din plånbok, som om den tålmodigt väntar på att få följa med ut i staden. Ytterdörren leder ut till trapphuset och stadens ständiga ljud av spårvagnar och måsar.",
        "alt_text": "Du står i hallen.",
        "seen": 0,
        "keywords": ["gå", "ta"],
        "vägar": ["Gå syd (Sovrum)", "Gå norr (Spårvagnshållplatsen)", "Gå väst (Köket)", "Gå öst (Badrummet)"],
        "items": ["plånbok"]
    },

    2: {  # Köket
        "text": "Köket är litet men funktionellt. I diskhon ligger några tallrikar som du lovade dig själv att diska 'senare'. Kylskåpet brummar trött och innehållet består mest av energidryck, ketchup och något oidentifierbart i en matlåda.",
        "alt_text": "Du är i köket. Disken väntar fortfarande.",
        "seen": 0,
        "keywords": ["gå", "öppna", "använd"],
        "vägar": ["Gå öst (Hallen)", "Öppna kylskåp", "Använd diskho"]
    },

    3: {  # Badrummet
        "text": "Badrummet är litet men rent nog. En spegel hänger över handfatet och reflekterar en student som ser ut att behöva mer sömn och mindre existentiell stress. Duschen droppar långsamt i bakgrunden.",
        "alt_text": "Du är i badrummet. Duschen droppar fortfarande.",
        "seen": 0,
        "keywords": ["gå", "använd"],
        "vägar": ["Gå väst (Hallen)", "Använd spegel", "Använd dusch", "Använd tandborste"]
    },

    4: {  # Spårvagnshållplatsen
        "text": "Den lilla spårvagnshållplatsen ligger bara ett stenkast från din studentlägenhet. En sliten bänk står under ett genomskinligt tak som skyddar mot Guteburgs eviga småregn. En elektronisk skylt blinkar halvt pålitligt och visar avgångar som ibland känns mer som förslag än löften.",
        "alt_text": "Du står vid hållplatsen och väntar på vagnen.",
        "seen": 0,
        "keywords": ["gå", "titta"],
        "vägar": ["Gå syd (Hallen)", "Gå öst (Koppartorget)", "Gå väst (Campus)", "Titta skylt"]
    },

    5: {  # Koppartorget
        "text": "Koppartorget är ett livligt torg omgivet av caféer, små butiker och människor som verkar ha mer kontroll över sina liv än du. I mitten står en grönskimrande staty vars syfte ingen riktigt minns.",
        "alt_text": "Du är på Koppartorget. Statyn stirrar tomt på dig.",
        "seen": 0,
        "keywords": ["gå", "titta"],
        "vägar": ["Gå syd (Andra Kortgatan)", "Gå väst (Spårvagnshållplatsen)", "Titta staty"]
    },

    6: {  # Campus Ekholmen
        "text": "Du är på Campus Ekholmen. Ett modernt universitetsområde fyllt av glasbyggnader, stressade studenter och kaffemaskiner som aldrig får vila.",
        "alt_text": "Du är på Campus. Kunskapens högborg (och dyrt kaffe).",
        "seen": 0,
        "keywords": ["gå"],
        "vägar": ["Gå öst (Spårvagnshållplatsen)"]
    },

    7: {  # Andra Kortgatan
        "text": "Andra Kortgatan är en livlig gata fylld av pubar, barer och neonljus. Här samlas studenter, nattugglor och folk som påstår att de 'bara ska ta en öl'. Det är sällan sant. Du ser skylten för puben 'Up Over' en trappa upp.",
        "alt_text": "Du står på Andra Kortgatan mitt i neonljuset. Puben Up Over väntar.",
        "seen": 0,
        "keywords": ["gå"],
        "vägar": ["Gå norr (Koppartorget)", "Gå in (Up Over)"]
    },

    8: {  # Up Over
        "text": "Du kliver in på puben Up Over, som ligger en trappa upp från gatan. Lokalen är mysig med dunkla ljus och lågmäld jazzmusik. En bardisk löper längs ena väggen, och i ett hörn sitter en ensam främling som ser ut som en äldre akademiker. Bartendern nickar åt dig.",
        "alt_text": "Du är tillbaka på Up Over. Musiken spelar fortfarande.",
        "seen": 0,
        "keywords": ["gå", "prata"],
        "vägar": ["Gå ut (Andra Kortgatan)", "Prata med bartendern"]
    },

    9: {  # Tentasalen
        "text": "Du sitter i tentasalen. Känslan av att glömma allt du pluggat in är påtaglig. Runt omkring dig sitter andra studenter som också ser ut att ha glömt allt. En tentavakt går långsamt fram och tillbaka, och varje gång han tittar på dig känns det som att han vet att du inte kan någonting.",
        "alt_text": "Du sitter i tentasalen. Känslan av att glömma allt du pluggat in är påtaglig.",
        "seen": 0,
        "keywords": ["skriv", "använd"],
        "vägar": ["Skriv tenta", "Använd energidryck"]
    },

    10: {  # Datormeny
        "text": "Vad vill du göra på datorn?",
        "keywords": ["plugga", "titta", "tillbaka"],
        "vägar": ["Plugga inför tenta", "Titta på brainrot", "Tillbaka till ditt sovrum"]
    },

    11: {  # Plugga
        "text": "Du pluggar lite kognitionsvetenskap.\n\nDu känner dig... smartare.",
        "give_point": 1,
        "forw_time": 1
    },

    12: {  # Brainrot
        "text": "Du tänker bara kolla en video.\n\nSedan en till.\n\nSedan en till.\n\nPlötsligt har en timme gått och du har sett trettio videor om en dansande duva, ett skrikande kylskåp och något som kallas 'Sigma-Spårvagn'.\n\nDu känner hur dina kognitiva funktioner långsamt lämnar kroppen.",
        "give_point": -1,
        "forw_time": 1
    },

    13: {  # Säng
        "text": "Du lägger dig ned i sängen och känner hur dina ögonlock blir tyngre och tyngre...\n\nDu vaknar upp en stund senare och märker att två timmar har passerat.",
        "forw_time": 2
    },

    14: {  # Kylskåp
        "text": "Kylskåpet brummar. Inuti hittar du en energidryck bland några vissna grönsaker.",
        "keywords": ["ta", "tillbaka"],
        "vägar": ["Tillbaka till köket"],
        "items": ["energidryck"]
    },

    15: {  # Diskho
        "text": "Här finns inget annat än dåligt samvete."
    },

    16: {  # Spegel
        "text": "Du tittar i spegeln. Du ser... kognitivt utmanad ut idag."
    },

    17: {  # Dusch
        "text": "Du kliver in i duschen och låter vattnet skölja bort gårdagens stress. Du känner dig fräschare."
    },

    18: {  # Tandborste
        "text": "Du borstar tänderna noga. Din andedräkt känns mycket bättre nu."
    },

    19: {  # Skylt
        "text": "Nästa vagn kommer om 4 minuter. Eller 12. Den ändrar sig hela tiden."
    },

    20: {  # Staty
        "text": "En man i brons som pekar mot horisonten. Han ser ut att ha bättre koll än du."
    },

    21: {  # Barmeny
        "text": "Vad vill du göra vid baren?",
        "keywords": ["köp", "bjuda", "tillbaka"],
        "vägar": ["Köp en öl", "Bjud en främling", "Tillbaka till puben"]
    },

    22: {  # Köp öl
        "text": "Du köper en öl åt dig själv och njuter av den i lugn och ro. Det känns skönt att koppla av.",
        "forw_time": 2,
        "krav": "plånbok"
    },

    23: {  # Bjud öl
        "text": "Du bjuder främlingen i hörnet på en öl. Det visar sig vara en professor i kognitionsvetenskap! Ni har ett djupt, lärorikt samtal om ämnet.",
        "give_point": 2,
        "forw_time": 2,
        "krav": "plånbok"
    },

    997: {  # Sov eller festa
        "text": "Det börjar bli sent, vad vill du göra nu?",
        "keywords": ["gå"],
        "vägar": ["Gå och vila upp dig till morgondagen", "Gå och festa"],
        "forw_time": 1
    },

    998: {  # Du sov natten innan
        "text": "Din väckarklocka ljuder. Trots att det är tidigare än vad du vanligtvis går upp vaknar du utvilad och (hyfsat) redo för dagen framför dig.",
        "keywords": ["gå"],
        "vägar": ["Gå till tentasalen"],
        "give_point": 1,
        "forw_time": 1
    },

    999: {  # Du festade natten innan
        "text": "Väckarklockan ljuder, men du har svårt att ta dig upp från sängens underbara värme. Du har svårt att minnas vad som hände igår kväll; i alla fall tog du dig hem efteråt. Du vill gärna somna om lite, men känslan att du håller på att glömma någonting viktigt är en konstant, gnagande känsla.",
        "keywords": ["gå"],
        "vägar": ["Gå och vila igen", "Gå till tentasalen"],
        "give_point": -1,
        "forw_time": 1
    },

    1000: {  # Energidryck i tentasalen
        "text": "Du dricker energidrycken och känner dig genast mycket piggare!",
        "krav": "energidryck",
        "give_point": 1,
        "remove_item": "energidryck"
    },

    "end1": {  # Du försov dig
        "text": "Du vaknar igen och kollar på din telefon. Plötsligt inser du att tentamen var idag, och du hade precis försovit dig! Sömnen var väl ändå värd det, tänker du för dig själv.\n\nOmtentan finns ju alltid.\n\nUNDERKÄND",
        "keywords": ["avsluta"],
        "vägar": ["Skriv 'avsluta' för att avsluta spelet."],
        "forw_time": 2
    },

    "end2": {  # Underkänd på tentan
        "text": "Du lämnar in tentan med en dålig känsla i magen. När resultatet kommer blir det ett tydligt besked: UNDERKÄND.\n\nOmtentan finns alltid.",
        "keywords": ["avsluta"],
        "vägar": ["Skriv 'avsluta' för att avsluta spelet."]
    },

    "end3": {  # Godkänd på tentan
        "text": "Du lämnar in tentan med skakiga händer. När resultatet kommer vågar du knappt titta... men du KLARADE det!\n\nGODKÄND.",
        "keywords": ["avsluta"],
        "vägar": ["Skriv 'avsluta' för att avsluta spelet."]
    }
}
