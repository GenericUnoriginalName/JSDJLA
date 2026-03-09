import arcade

GameWindow = arcade.Window(title="buuullshiii", width=1980, height=1080)

class gameview(arcade.View):
    def __init__(self):
        super().__init__()
        self.title_text = arcade.Text("Det här är helt vanlig text. Det finns inga hemligheter och inga mysterier. Särkligt inte om du trycker på mellanslag. Inget kommer att hända om du trycker mellanslag. Det skulle vara helt onödigt att hålla ner mellanslag och det borde du inte göra.",
                                        x=85, y=980, color=arcade.color.GO_GREEN, font_size=11,
                                        width=950, align="left", multiline=True)

    def on_draw(self) -> None:
        self.clear((6, 12, 6))
        self.title_text.draw()

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.SPACE:
             self.update_text("Din mamma och pappa på pizza!")
    
    def on_key_release(self, symbol, modifiers):
        if symbol == arcade.key.SPACE:
             self.update_text("Det här är helt vanlig text. Det finns inga hemligheter och inga mysterier. Särkligt inte om du trycker på mellanslag. Inget kommer att hända om du trycker mellanslag. Det skulle vara helt onödigt att hålla ner mellanslag och det borde du inte göra.")
    
    def update_text(self, new_text):
        self.title_text.text = new_text



game = gameview()
GameWindow.show_view(game)
arcade.run()

