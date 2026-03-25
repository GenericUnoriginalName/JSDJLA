# Struktur för denna fil: (It just works)
# keywords = { Dictionary 1
#       
#       "gå":{ Första nyckelord, leder in i dictionary 2
#
#               "kök": { Nästa nyckelord, leder in i dictionary 3
#
#			        "events": { < Detta dictionary kontrollerar vilket event valet ska skicka, beroende på föregående event
#
#				            0:1 < Exempelvis innebär detta att: 
#				            Om spelaren, i event 0, valde "gå test", så ska valet efterföljas av event 1 				
#
#				            }
#
#                       }
#               }
#       }
# Fortsätt på samma sätt, annars fungerar inte logiken

keywords = {

	"gå":{
	
		"norr":{

			"events": { 0:1 , 1:4, 7:5, } 

		},

        "syd":{

            "events": { 1:0, 4:1, 5:7}

        },

        "öst":{

            "events": { 1:3, 2:1, 4:5, 6:4 } # 9:6 kanske bör tas bort

        },

        "väst":{

            "events": { 1:2, 3:1, 4:6, 5:4 }

        },

        "in":{

            "events": { 7:8 }

        },

        "ut":{

            "events": { 8:7 }

        },

        "vila":{

            "events": { 0:13, 997:998, 999:"end1" } # Bestämt slut

        },

        "festa":{

            "events":{ 997:999 }

        },

        "tentasalen":{

            "events":{ 998:9, 999:9 }
        }
	},

    "använd": {

        "dator": {

            "events": { 0:10 }

        },

        "kylskåp": {

            "events": { 2:14 }

        },

        "diskho": {

            "events": { 2:15 }

        },

        "spegel": {

            "events": { 3:16 }

        },

        "dusch": {

            "events": { 3:17 }

        },

        "tandborste": {

            "events": { 3:18 }

        },

        "energidryck":{

            "events": { 9:1000 }

        }

    },

    "öppna": {

        "kylskåp": {

            "events": { 2:14 }

        }

    },

    "plugga": {

        "tenta": {

            "events": { 10:11 }

        }
    },

    "titta": {

        "skylt": {

            "events": { 4:19 }

        },

        "staty": {

            "events": { 5:20 }

        },
        
        "brainrot": {

            "events": { 10:12}

        }
    },

    "tillbaka": {

        "sovrum": {

            "events": { 10:0 }
        },

        "pub": {

            "events": { 21:8 }
        },

        "puben": {

            "events": { 21:8 }
        },

        "köket": {

            "events": { 14:2 }
        }
    },

    "köp": {

        "öl": {

            "events": { 21:22 }

        }
    },

    "bjud": {

        "främling": {

            "events": { 21:23 }

        }
    },

    "prata": {

        "bartendern": {

            "events": { 8:21 }

        }
    },

    "ta": [

        "plånbok", "energidryck"

    ],

    "skriv": {

        "tenta": {

            "events": { 9:"end2" } # Sista valet som kan göras, slutet man får väljs i event_handler

        }
    }

}

"""
keywords = {
    "gå": {
        # Varje riktning innehåller en events-tabell där nyckeln är nuvarande rum och värdet är
        # vilket rum spelaren ska skickas till om den skriver till exempel "gå norr".
        # Det gör att samma kommando kan betyda olika saker beroende på var spelaren står.
        "norr": {
            "events": {
                0: 1,
                1: 4,
                4: 5,
                5: 7,
                6: 4,
                7: 5,
                8: 7,
                9: 6
            }
        },
        "syd": {
            "events": {
                1: 0,
                4: 1,
                5: 7,
                7: 5
            }
        },
        "väst": {
            "events": {
                1: 2,
                3: 1,
                4: 6,
                5: 4,
                6: 9
            }
        },
        "öst": {
            "events": {
                1: 3,
                2: 1,
                4: 5,
                6: 4,
                9: 6
            }
        },
        "in": {
            "events": {
                7: 8
            }
        },
        "ned": {
            "events": {
                8: 7
            }
        }
    },
    "titta": {
        "description": "Används för att undersöka saker"
    },
    "använd": {
        "description": "Används för interaktioner"
    },
    "öppna": {
        "description": "Används för att öppna något"
    }
}
"""