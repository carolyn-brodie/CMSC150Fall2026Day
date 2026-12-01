import pyglet
pyglet.options.dpi_scaling = "stretch"



import arcade

class Test(arcade.Window):
    def __init__(self):
        super().__init__(800, 600, "corner test")

    def on_draw(self):
        self.clear()
        w, h = self.width, self.height
        arcade.draw_circle_filled(w - 30, h - 30, 20, arcade.color.RED)
        arcade.draw_circle_filled(30, 30, 20, arcade.color.BLUE)

print(arcade.__version__)
Test()
arcade.run()