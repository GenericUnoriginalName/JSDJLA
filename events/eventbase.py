# Test för logik.
# En tänkt struktur är likt detta: (Detta är bara exempel på nyckelord och så)
# events = { Dictionary
#	
# 	0:{ Första eventet (det första man ser efter "start"), leder in i dictionary 2
#
#		"text":"Test1", < Text (str), NAMN används där spelarens namn ska användas
# 				
#		"seen":0, < Hur många gånger eventet har setts () (int)
#
#		"alt_text":"Test2" < Om eventet setts en gång redan, ska denna text visas istället.
#		Ex. Spelaren går från rum1 till rum2, om spelaren sedan återvänder till rum1 behöver spelaren bara kortfattat veta dess val och var den är
#		("Du återvänder till rum1. Du kan:..." istället för "rum1 är stort, halvätna chips finns utspridda på golvet och...")
#
#		"keywords": ["gå", "norr"] < Varje event kommer inkludera val, därför ska eventet ge en lista på nyckelord som finns i "keywordbase.py"
#		OM DETTA ELEMENT INTE INKLUDERAS KOMMER PROGRAMMET KRASHA UTAN NÅGRA ÖVERLEVARE
#
#		"forw_time": x < Likt "give_point" kan detta element uteslutas om eventet inte tar => 2 timmar
#
# 	},
# }

# Schemaöversikt för events/interactables:
# - Event (obligatoriskt): name, text, keywords, exits, items, interactables
# - Event (valfritt): alt_text, seen, forw_time
# - Interactable (obligatoriskt): text
# - Interactable (valfritt): choices, reveal_items, give_points, forw_time, end_game,
#   requires_item, consume_item
# - Choice (obligatoriskt): text
# - Choice (valfritt): give_points, forw_time, requires_item, consume_item, one_time, end_game

events = {

    0: {
        "name": "Sovrummet",
        "text": "Du vaknar tvärt i din säng, svettig efter en mardröm. I drömmen satt du i en enorm tentasal medan examinatorn långsamt skrev \n \"UNDERKÄND\" på ditt prov i röd krita. När du sätter dig upp i sängen inser du något mycket värre. Tentamen är imorgon... Och du har inte pluggat...\n\nDitt lilla sovrum är stökigt men hemtrevligt. En obäddad säng står i mitten och bredvid den ligger kurslitteratur i kognitionsvetenskap staplad i ett hotfullt torn. På skrivbordet står en dator omgiven av kaffekoppar från tidigare panikpluggsessioner.\n\nUtgångar: norr",
        "alt_text": "Du är i ditt sovrum. Sängen lockar, men datorn påminner om tentan.",
        "seen": 0,
        "keywords": ["gå", "använd", "titta"],
        "exits": {
            "norr": 1
        },
        "items": [],
        "interactables": {
            "dator": {
                "text": "Vad vill du göra med datorn?",
                "choices": {
                    "plugga": {"text": "Du pluggar lite kognitionsvetenskap.\n\nDu känner dig… smartare.", "give_points": 1, "forw_time": 1},
                    "brainrot": {"text": "Du tänker bara kolla en video.\n\nSedan en till.\n\nSedan en till.\n\nPlötsligt har en timme gått och du har sett trettio videor om en dansande duva, ett skrikande kylskåp och något som kallas \"Sigma-Spårvagn\".\n\nDu känner hur dina kognitiva funktioner långsamt lämnar kroppen.", "forw_time": 1}
                }
            },
            "säng": {"text": "Du lägger dig ned i sängen och känner hur dina ögonlock blir tyngre och tyngre...\n\nDu vaknar upp en stund senare och märker att två timmar har passerat", "forw_time": 2}
        }
    },

    1: {
        "name": "Hallen",
        "text": "Hallen är smal och fylld av skor, jackor och en ryggsäck som du antagligen borde ha packat inför tentan. På en liten hylla vid dörren ligger din plånbok, som om den tålmodigt väntar på att få följa med ut i staden. Ytterdörren leder ut till trapphuset och stadens ständiga ljud av spårvagnar och måsar.\n\nUtgångar: norr (ut), syd (sovrum), väst (kök), öst (badrum)",
        "alt_text": "Du står i hallen.",
        "seen": 0,
        "keywords": ["gå", "ta", "titta"],
        "exits": {
            "syd": 0,
            "norr": 4,
            "väst": 2,
            "öst": 3
        },
        "items": ["plånbok"],
        "interactables": {
            "ryggsäck": {"text": "En sliten ryggsäck. Den ser tung ut även när den är tom."}
        }
    },

    2: {
        "name": "Köket",
        "text": "Köket är litet men funktionellt. I diskhon ligger några tallrikar som du lovade dig själv att diska 'senare'. Kylskåpet brummar trött och innehållet består mest av energidryck, ketchup och något oidentifierbart i en matlåda.\n\nUtgångar: öst",
        "alt_text": "Du är i köket. Disken väntar fortfarande.",
        "seen": 0,
        "keywords": ["gå", "öppna", "ta", "titta"],
        "exits": {
            "öst": 1
        },
        "items": [],
        "interactables": {
            "kylskåp": {"text": "Kylskåpet brummar. Inuti hittar du en energidryck bland några vissna grönsaker.", "reveal_items": ["energidryck"]},
            "diskho": {"text": "Här finns inget annat än dåligt samvete."}
        }
    },

    3: {
        "name": "Badrummet",
        "text": "Badrummet är litet men rent nog. En spegel hänger över handfatet och reflekterar en student som ser ut att behöva mer sömn och mindre existentiell stress. Duschen droppar långsamt i bakgrunden.\n\nUtgångar: väst",
        "alt_text": "Du är i badrummet. Duschen droppar fortfarande.",
        "seen": 0,
        "keywords": ["gå", "titta", "använd"],
        "exits": {
            "väst": 1
        },
        "items": [],
        "interactables": {
            "spegel": {"text": "Du tittar i spegeln. Du ser... kognitivt utmanad ut idag."},
            "dusch": {"text": "Du kliver in i duschen och låter vattnet skölja bort gårdagens stress. Du känner dig fräschare."},
            "tandborste": {"text": "Du borstar tänderna noga. Din andedräkt känns mycket bättre nu."}
        }
    },

    4: {
        "name": "Spårvagnshållplatsen",
        "text": "Den lilla spårvagnshållplatsen ligger bara ett stenkast från din studentlägenhet. En sliten bänk står under ett genomskinligt tak som skyddar mot Guteburgs eviga småregn. En elektronisk skylt blinkar halvt pålitligt och visar avgångar som ibland känns mer som förslag än löften.\n\nUtgångar: syd (hem), öst (torget), väst (campus)",
        "alt_text": "Du står vid hållplatsen och väntar på vagnen.",
        "seen": 0,
        "keywords": ["gå", "titta"],
        "exits": {
            "syd": 1,
            "öst": 5,
            "väst": 6
        },
        "items": [],
        "interactables": {
            "skylt": {"text": "Nästa vagn kommer om 4 minuter. Eller 12. Den ändrar sig hela tiden."}
        }
    },

    5: {
        "name": "Koppartorget",
        "text": "Koppartorget är ett livligt torg omgivet av caféer, små butiker och människor som verkar ha mer kontroll över sina liv än du. I mitten står en grönskimrande staty vars syfte ingen riktigt minns.\n\nUtgångar: syd, väst",
        "alt_text": "Du är på Koppartorget. Statyn stirrar tomt på dig.",
        "seen": 0,
        "keywords": ["gå", "titta"],
        "exits": {
            "väst": 4,
            "syd": 7
        },
        "items": [],
        "interactables": {
            "staty": {"text": "En man i brons som pekar mot horisonten. Han ser ut att ha bättre koll än du."}
        }
    },

    6: {
        "name": "Campus Ekholmen",
        "text": "Du är på Campus Ekholmen. Ett modernt universitetsområde fyllt av glasbyggnader, stressade studenter och kaffemaskiner som aldrig får vila.\n\nUtgångar: öst",
        "alt_text": "Du är på Campus. Kunskapens högborg (och dyrt kaffe).",
        "seen": 0,
        "keywords": ["gå"],
        "exits": {
            "öst": 4,
            "väst": 9
        },
        "items": [],
        "interactables": {}
    },

    7: {
        "name": "Andra Kortgatan",
        "text": "Andra Kortgatan är en livlig gata fylld av pubar, barer och neonljus. Här samlas studenter, nattugglor och folk som påstår att de 'bara ska ta en öl'. Det är sällan sant. Du ser skylten för puben 'Up Over' en trappa upp.\n\nUtgångar: norr, in (pub)",
        "alt_text": "Du står på Andra Kortgatan mitt i neonljuset. Puben Up Over väntar.",
        "seen": 0,
        "keywords": ["gå"],
        "exits": {
            "norr": 5,
            "in": 8
        },
        "items": [],
        "interactables": {}
    },
    
	8: {
        "name": "Up Over",
        "text": "Du kliver in på puben Up Over, som ligger en trappa upp från gatan. Lokalen är mysig med dunkla ljus och lågmäld jazzmusik. En bardisk löper längs ena väggen, och i ett hörn sitter en ensam främling som ser ut som en äldre akademiker. Bartendern nickar åt dig.\n\nUtgångar: ned (ut)",
        "alt_text": "Du är tillbaka på Up Over. Musiken spelare fortfarande.",
        "seen": 0,
        "keywords": ["gå", "använd", "titta"],
        "exits": {
            "ned": 7
        },
        "items": [],
        "interactables": {
            "bar": {
                "text": "Vad vill du göra vid baren?",
                "choices": {
                    "köp": {"text": "Du köper en öl åt dig själv och njuter av den i lugn och ro. Det känns skönt att koppla av.", "forw_time": 2, "requires_item": "plånbok"},
                    "bjuda": {"text": "Du bjuder främlingen i hörnet på en öl. Det visar sig vara en professor i kognitionsvetenskap! Ni har ett djupt, lärorikt samtal om ämnet.", "give_points": 2, "forw_time": 2, "requires_item": "plånbok", "one_time": True}
                }
            }
        }
    },

	9: {
		"name": "Tentasalen",
		"text": "Du sitter i tentasalen. Känslan av att glömma allt du pluggat in är påtaglig. Runt omkring dig sitter andra studenter som också ser ut att ha glömt allt. En tentavakt går långsamt fram och tillbaka, och varje gång han tittar på dig känns det som att han vet att du inte kan någonting.",
        "alt_text": "Du sitter i tentasalen. Känslan av att glömma allt du pluggat in är påtaglig.",
        "seen": 0,
        "keywords": ["gå", "använd"],
		"exits": {
            "öst": 6
		},
		"items": [],
		"interactables": {
            "prov": {"text": "Du lämnar in tentan och väntar på resultatet...", "end_game": True},
            "energidryck": {"text": "Du dricker energidrycken och känner dig genast mycket piggare!", "give_points": 1, "requires_item": "energidryck", "consume_item": True}
		}
	},
}
#     10: {  						
#        "name": "",  			# läsbart namn för eventet/rum
#        "text": "",  			# huvudtext som visas vid första besök
#        "alt_text": "",  		# alternativ text efter första visning
#        "keywords": [],  		# tillåtna nyckelord (måste finnas i keywordbase)
#        "exits": {},  			# riktningar → id:n för navigering
#        "items": [],  			# föremål som spelaren kan plocka upp
#        "interactables": {}  	# objekt i rummet som spelaren kan interagera med
#    },