# Test för logik.
# En tänkt struktur är likt detta: (Detta är bara exempel på nyckelord och så)
# events = { Dictionary
#	
# 	0:{ Första eventet (det första man ser efter "start"), leder in i dictionary 2
#
#		"text": < Text
# 		"""
# 		Detta är en testtext,
# 		pay it no mind. 
# 		""",	
# 				
#		"seen":0, < Hur många gånger eventet har setts (möjligen onödigt)
#
#		"req_seen":1, < Hur många gånger eventet ska ses för att ett annat event ska visas istället (Behöver inte vara med)
#
#		"alt_event":999 < Vilket event som ska köras istället (Behöver inte vara med)
#
# 	},
# }

events = {

	0:{

		"text":"""
		Detta är en testtext,
		pay it no mind. """,

		"seen":0

	}

}
