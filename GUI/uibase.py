import arcade

GameWindow = arcade.Window(title="buuullshiii")
GameWindow.center_window()
flair = ">_"

class gameview(arcade.View):
    def __init__(self):
        super().__init__()
        self.main_text = arcade.Text("Test text men mycket längre än så så att det blir en ny rad. Alltså mycket längre än så så att det blir en ny rad. Alltså mycket längre än så så att det blir",
                                        x=15, y=690, color=arcade.color.CARIBBEAN_GREEN, font_size=13,
                                        width=990, align="left", multiline=True)
        
        self.side_text = arcade.Text("Side text",
                                        x=1025, y=690, color=arcade.color.CARIBBEAN_GREEN, font_size=13,
                                        width=250, align="left", multiline=True)

        self.batch = arcade.shape_list.ShapeElementList()
        
        big_square = arcade.shape_list.create_rectangle_outline(center_x=510, center_y=385, width=1000, height=650,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        side_square = arcade.shape_list.create_rectangle_outline(center_x=1145, center_y=360, width=250, height=700,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        bottom_square = arcade.shape_list.create_rectangle_outline(center_x=510, center_y=30, width=1000, height=40,
                                                                 color=arcade.color.CARIBBEAN_GREEN)

        self.batch.append(big_square)
        self.batch.append(side_square)
        self.batch.append(bottom_square)

        self.text = arcade.Text(flair + "", x=15, y=25, width=975, height=100,
                                 color=arcade.color.CARIBBEAN_GREEN, font_size=13, multiline=True)
        
        self.music = arcade.Sound(":resources:music/funkyrobot.mp3")
        self.music.play(loop=True, volume=0.1)

    def on_draw(self) -> None:
        self.clear((6, 18, 6))
        self.main_text.draw()
        self.side_text.draw()
        self.batch.draw()
        self.text.draw()
    
    def on_text(self, text):
        if self.text.text == flair:
            self.text.text = "> " + text
        else:
            self.text.text += text
    
    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            self.add_side_text(self.text.text [2:])
            self.text.text = flair
        if key == arcade.key.BACKSPACE:
            if self.text.text == flair:
                pass
            else:
                self.text.text = self.text.text[:-1]
                if self.text.text == ">":
                    self.text.text = flair
    
    def update_main_text(self, new_text):
        self.main_text.text = new_text
    
    def add_side_text(self, new_text):
        self.side_text.text += "\n" + new_text


game = gameview()
GameWindow.show_view(game)
arcade.run()

