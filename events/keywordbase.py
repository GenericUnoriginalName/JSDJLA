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

            "events": { 1:2, 3:1, 4:6, 5:4 } # 6:9 kanske, likt ovan, inte ska användas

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

        "energidryck":{

            "events": { 9:1000 }

        }

    },

    "plugga": {

        "tenta": {

            "events": { 10:11 }

        }
    },

    "titta": {
        
        "brainrot": {

            "events": { 10:12}

        }
    },

    "tillbaka": {

        "sovrum": {

            "events": { 10:0 }
        }
    },

    "ta": [

        "plånbok", "energidryck"

    ],

    "gör": {

        "tenta": {

            "events": { 9:"end2" } # Sista valet som kan göras, slutet man får väljs i event_handler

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
"""