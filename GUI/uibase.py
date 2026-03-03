import arcade

Thingy = arcade.Window(title="buuullshiii")
Thingy.center_window()

class gameview(arcade.View):
    def __init__(self):
        super().__init__()
        self.title_text = arcade.Text("Dan före tentan var Sam lite trött och visste inte vad han skulle göra... Sedan skriver jag mer och mer och mer och mer och mer och mer och mer och mer och mer och mer och mer och mer och mer...",
                                       x=85, y=650, color=arcade.color.GREEN, font_size=11)

    def on_draw(self) -> None:
        self.clear((6, 12, 6))
        self.title_text.draw()



game = gameview()
Thingy.show_view(game)
arcade.run()