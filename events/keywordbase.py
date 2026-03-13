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
        "description": "Används för att förflytta sig mellan rum"
    },
    "ta": {
        "description": "Används för att plocka upp föremål"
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
