# Test för logik.
# En tänkt struktur är likt detta: (Detta är bara exempel på nyckelord och så)
# keywords = { Dictionary 1
#       
#       "gå":{ Första nyckelord, leder in i dictionary 2
#
#               "kök": { Nästa nyckelord, leder in i dictionary 3
#
#			"events": { < Detta dictionary kontrollerar vilket event valet ska skicka, beroende på föregående event
#
#				0:1 < Exempelvis innebär detta att: 
#				Om spelaren, i event 0, valde "gå test", så ska valet efterföljas av event 1 				
#
#				}
#
#                       }
#               }
#
#       }
"""
keywords = {

	"gå":{
	
		"test":{

			"events": { 0:1 } # Forts med { x:y, z:å, ä:ö, ... }  osv.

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
