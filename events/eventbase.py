# Test för logik.
# En tänkt struktur är likt detta: (Detta är bara exempel på nyckelord och så)
# events = { Dictionary
#	
# 	0:{ Första eventet (det första man ser efter "start"), leder in i dictionary 2
#
#		"text":"Detta är en testtext, pay it no mind", < Text (str), NAMN används där spelarens namn ska användas
# 				
#		"seen":0, < Hur många gånger eventet har setts (möjligen onödigt) (int)
#
#		"req_seen":1, < Hur många gånger eventet ska ses för att ett annat event ska visas istället (Behöver inte vara med) (int)
#
#		"alt_event":999 < Vilket event som ska köras istället (Behöver inte vara med) (int)
#
#		"choice": True < Om eventet ska följas av spelaren behöver göra input/ göra ett val (True)
#
#		"keywords": ["gå", "norr"] < Om "choice" är True, vilka nyckelord ska då skriptet reagera på? (list + 2 nyckelord)
#
# 	},
# }

events = {

	0:{

		"text":"NAMN ville ha en testtext, här är den",

		"seen":0,
		
		"choice": True,

		"keywords": ["gå", "test"]
	},

	1:{
		"text":"Detta är en till testtext som NAMN ville ha, lmao",

		"seen":0
	
	}

}
