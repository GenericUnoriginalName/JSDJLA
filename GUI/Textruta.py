
import arcade

class MyGameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.set_location(300, 200)
        
        arcade.set_background_color(arcade.color.WHITE)

        self.text = arcade.Text(
            "",
            self.width // 2,
            self.height // 2,
            arcade.color.CARIBBEAN_GREEN,
            100,
            anchor_x="center",
            anchor_y="center",
            width=650,
            multiline=True
        )

    def on_draw(self):
        self.clear()
        self.text.draw()

    def on_text(self, text):
        self.text.text += text

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            self.text.text = ""
        if key == arcade.key.BACKSPACE:
            self.text.text = self.text.text[:-1]
                
MyGameWindow(1000, 600, "Korv är gott")
arcade.run()