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

# VIKTIG INFORMATION!
# Istället för att valen som spelaren kan göra är begravet i texten, använd tre citat-tecken efter varandra. Exempelvis:
# """Detta är en
# liten
# 
# testtext"""
# Detta gör så att strängen använder indentionerna och visar upp texten som det står i koden. På så sätt kan vi skilja texten och valen i samma event

events = {

	0:{ # < Eventet direkt efter spelaren angett sitt namn

		"text":"Testar", # < Huvudsakliga texten

		"keywords": ["gå", "test"]
	},

	1:{
		"text":"Detta är en till testtext som NAMN ville ha. NAMN gillar",

		"keywords": ["e", "f"]
	
	}

}
