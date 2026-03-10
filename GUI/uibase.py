import arcade

GameWindow = arcade.Window(title="buuullshiii", width=1980, height=1080)

class gameview(arcade.View):
    def __init__(self):
        super().__init__()
        self.main_text = arcade.Text("Det här är helt vanlig text. Det finns inga hemligheter och inga mysterier. Särkligt inte om du trycker på mellanslag. Inget kommer att hända om du trycker mellanslag. Det skulle vara helt onödigt att hålla ner mellanslag och det borde du inte göra.",
                                        x=85, y=980, color=arcade.color.CARIBBEAN_GREEN, font_size=16,
                                        width=970, align="left", multiline=True)

        self.batch = arcade.shape_list.ShapeElementList()
        
        big_square = arcade.shape_list.create_rectangle_outline(center_x=560, center_y=610, width=980, height=800,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        side_square = arcade.shape_list.create_rectangle_outline(center_x=1260, center_y=535, width=300, height=950,
                                                                 color=arcade.color.CARIBBEAN_GREEN)
        bottom_square = arcade.shape_list.create_rectangle_outline(center_x=560, center_y=110, width=980, height=100,
                                                                 color=arcade.color.CARIBBEAN_GREEN)

        self.batch.append(big_square)
        self.batch.append(side_square)
        self.batch.append(bottom_square)


    def on_draw(self) -> None:
        self.clear((6, 18, 6))
        self.main_text.draw()
        self.batch.draw()
    
    def update_text(self, new_text):
        self.main_text.text = new_text


game = gameview()
GameWindow.show_view(game)
arcade.run()

