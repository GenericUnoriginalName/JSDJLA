import arcade

GameWindow = arcade.Window(title="buuullshiii", width=1980, height=1080)
flair = ">_"

class gameview(arcade.View):
    def __init__(self):
        super().__init__()
        self.main_text = arcade.Text("Det här är helt vanlig text. Det finns inga hemligheter och inga mysterier. Särkligt inte om du trycker på mellanslag. Inget kommer att hända om du trycker mellanslag. Det skulle vara helt onödigt att hålla ner mellanslag och det borde du inte göra.",
                                        x=85, y=980, color=arcade.color.CARIBBEAN_GREEN, font_size=16,
                                        width=975, align="left", multiline=True)

        self.batch = arcade.shape_list.ShapeElementList()
        
        big_square = arcade.shape_list.create_rectangle_outline(center_x=570, center_y=680, width=1000, height=660,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        side_square = arcade.shape_list.create_rectangle_outline(center_x=1260, center_y=650, width=300, height=720,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        bottom_square = arcade.shape_list.create_rectangle_outline(center_x=570, center_y=310, width=1000, height=40,
                                                                 color=arcade.color.CARIBBEAN_GREEN)

        self.batch.append(big_square)
        self.batch.append(side_square)
        self.batch.append(bottom_square)

        self.text = arcade.Text(flair + "", x=85, y=305, width=975, height=100,
                                 color=arcade.color.CARIBBEAN_GREEN, font_size=16, multiline=True)
        
        self.music = arcade.Sound(":resources:music/1918.mp3")
        self.music.play(loop=True, volume=0.3)


    def on_draw(self) -> None:
        self.clear((6, 18, 6))
        self.main_text.draw()
        self.batch.draw()
        self.text.draw()
    
    def on_text(self, text):
        if self.text.text == flair:
            self.text.text = ">" + text
            if self.text.text == ">" + "\n":
                self.text.text = flair
        else:
            self.text.text += text
    
    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            self.text.text = flair
        if key == arcade.key.BACKSPACE:
            if self.text.text == flair:
                pass
            else:
                self.text.text = self.text.text[:-1]
                if self.text.text == ">":
                    self.text.text = flair
    
    def update_text(self, new_text):
        self.main_text.text = new_text


game = gameview()
GameWindow.show_view(game)
arcade.run()

