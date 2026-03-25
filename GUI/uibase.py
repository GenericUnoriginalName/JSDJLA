import os
from pathlib import Path
from sys import path
import arcade

base_dir = str(Path(os.path.dirname(__file__)).parent)
path.append(os.path.join(base_dir, "logic"))

def wrap_text_by_words(text, max_width, font_size=13, font_name="Arial"):
    #Wrap text by words istället för att dela på orden, behåll line breaks.
    paragraphs = text.split('\n')
    wrapped_paragraphs = []
    
    for paragraph in paragraphs:
        words = paragraph.split()
        if not words:  # Tom linje, bevara den
            wrapped_paragraphs.append("")
            continue
            
        lines = []
        current_line = ""
        
        for word in words:
            test_line = (current_line + " " + word).strip()
            # Ungefärlig bredd
            estimated_width = len(test_line) * (font_size * 0.55)
            
            if estimated_width > max_width and current_line:
                lines.append(current_line)
                current_line = word
            else:
                current_line = test_line
        
        if current_line:
            lines.append(current_line)
        
        wrapped_paragraphs.append("\n".join(lines))
    
    return "\n".join(wrapped_paragraphs)

GameWindow = arcade.Window(width=1400, height=720, title="Textäventyr Tentadags")
GameWindow.center_window()
#För lite flair, standardsträngen som alltid syns i kommandorutan.
flair = "> "
clock_flair = ":00"
clock_flair2 = "0"
#Håller koll på tiden i spelet, används i update_clock()
clock_time = 8

#En klass som hanterar det mesta av det grafiska i spelet
class gameview(arcade.View):
    def __init__(self):
        super().__init__()
        #main_text som syns i den stora rutan i spelet.
        main_text_content = "Du vaknar tvärt i din säng efter en mardröm. I drömmen satt du i en enorm tentasal medan examinatorn långsamt skrev \"UNDERKÄND\" på din inlämnade tenta med en röd markör. När du sätter dig i din nu svettiga säng inser du något mycket värre än mardrömmen du precis vaknade av:\n\nTentamen är imorgon, och du har inte pluggat!\n\n(Vänligen skriv ditt namn för att fortsätta)"
        wrapped_main_text = wrap_text_by_words(main_text_content, 990, font_size=13)
        self.main_text = arcade.Text(wrapped_main_text,
                                        x=15, y=690, color=arcade.color.CARIBBEAN_GREEN, font_size=13,
                                        width=990, align="left", multiline=True)
        
        #side_text som syns i inventoryrutan.
        self.side_text = arcade.Text("Inventory:",
            x=1025, y=550, color=arcade.color.CARIBBEAN_GREEN, font_size=13,
            width=250, align="left", multiline=True)
        
        #choice_text beskriver valmöjligheter för användaren.
        self.choice_text = arcade.Text("", 
            x=15, y=275, color=arcade.color.CARIBBEAN_GREEN, font_size=13,
            width=975, align="left", multiline=True)

        #Text som syns i klockrutan.
        self.clock = arcade.Text("08:00", 
            x=1055, y=615, color=arcade.color.CARIBBEAN_GREEN,
            font_size=60, align="center")
        
        #De olika rutorna som UI:n består ut av.
        big_square = arcade.shape_list.create_rectangle_outline(center_x=510, center_y=385, width=1000, height=650,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        side_square = arcade.shape_list.create_rectangle_outline(center_x=1145, center_y=290, width=250, height=560,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        clock_square = arcade.shape_list.create_rectangle_outline(center_x=1145, center_y=645, width=250, height=130,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        bottom_square = arcade.shape_list.create_rectangle_outline(center_x=510, center_y=30, width=1000, height=40,
                                                                 color=arcade.color.CARIBBEAN_GREEN)

        #Får alla rutorna att ritas samtidigt och gör att det är lättare för datorn att köra spelet.
        self.batch = arcade.shape_list.ShapeElementList()

        self.batch.append(big_square)
        self.batch.append(side_square)
        self.batch.append(clock_square)
        self.batch.append(bottom_square)

		#Texten som användaren skriven in i kommandorutan.
        self.text = arcade.Text(flair + "", x=15, y=25, width=975, height=100,
                                 color=arcade.color.CARIBBEAN_GREEN, font_size=13, multiline=True)

    #Målar upp allt på skärmen
    def on_draw(self) -> None:
        self.clear((6, 18, 6))
        self.main_text.draw()
        self.side_text.draw()
        self.choice_text.draw()
        self.batch.draw()
        self.text.draw()
        self.clock.draw()
		
    def on_text(self, text):
        # on_text hanterar teckeninput (bokstäver/siffror) och bygger kommandoraden.
        # Själva körningen av kommandot sker först i on_key_press när Enter trycks.
        if self.text.text == flair:
            self.text.text = "> " + text
        else:
            self.text.text += text
    
    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            from flowlogic import req_uinput
            # Skicka vidare input utan prompt-prefixet "> ".
            submitted_text = self.text.text[2:]
            req_uinput(submitted_text)
            
            # Om kommandot stängde fönstret finns ingen giltig render-context kvar.
            # Då får vi inte uppdatera textobjekt, annars kraschar pyglet i callbacken.
            window_context = getattr(self.window, "context", None) if self.window else None
            if window_context is None:
                return

            # Återställ kommandoraden när fönstret fortfarande är aktivt.
            self.text.text = flair

        if key == arcade.key.BACKSPACE:
			#Ifall backspace-tangenten trycks ska senaste tecknet tas bort.
			#Om inget står skrivet, så ska inget tas bort.
            if self.text.text == flair:
                pass
            else:
                self.text.text = self.text.text[:-1]
                if self.text.text == ">":
                    self.text.text = flair
    
        #Ändrar huvudtexten i mitten av skärmen till det man skriver. Ser också till att texten byter rad relativt korrekt.
    def update_main_text(self, new_text):
        wrapped_text = wrap_text_by_words(new_text, 990, font_size=13)
        self.main_text.text = wrapped_text
        
    # Lägger till text i inventoryrutan
    def add_side_text(self, new_text):
        self.side_text.text += "\n" + new_text

  	#Tar bort text i inventoryrutan.
    def remove_side_text(self, text_to_remove):
        self.side_text.text = self.side_text.text.replace("\n" + text_to_remove, "")
        
    #Gör att klockan går framåt lika många timmar som man skriver. Använd clock_time variabeln om du vill använda tiden som en int.
    def update_clock(self, hours):
        global clock_time
        clock_time += hours
        # Klockan hålls inom 0-23 för att alltid visa giltig tid.
        if clock_time >= 24:
            clock_time -= 24
        if clock_time <= 9:
            self.clock.text = clock_flair2 + str(clock_time) + clock_flair
        else:
            self.clock.text = str(clock_time) + clock_flair


game = gameview()

def start():
        GameWindow.show_view(game)
        arcade.run()
