"""
Basic game template
"""
import arcade
from arcade.examples.procedural_caves_cellular import initialize_grid

# Constants
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
WINDOW_TITLE = "Template"
PLAYER_SCALING_FACTOR = .9

## You may have zero or more special Sprite classes here that inherit from arcade.sprite
## this is one that will bounce around.  You will probably need to change it.
## Note that this just defines the class and does not create My_Sprite objects


class My_Sprite (arcade.Sprite):
    def __init__(self, filename, scale):
        super().__init__(filename, scale=scale)

        self.change_x = 0

        self.change_y = 0

    def update(self, delta_time: float = 1 / 60):

        ## bounce off sides
        if self.left <= 0 or self.right >= WINDOW_WIDTH:
            print("there")
            self.change_x *= -1

        elif self.bottom <=0 or self.top >= WINDOW_HEIGHT:
            print("here")
            self.change_y *= -1


        super().update()




#################################################################################33

class InstructionView(arcade.View):
    """
    This class displays beginning instructions
    """
    def on_show_view(self):
        arcade.set_background_color(arcade.color.LIGHT_BLUE)

    def on_draw(self):
        self.clear()
        arcade.draw_text("This is an introduction ", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2,
                         arcade.color.BLACK, font_size=50, anchor_x="center")


    def on_mouse_press(self, _x, _y, _button, _modifiers):
        game_view = GameView()
        game_view.setup()
        self.window.show_view(game_view)


###############################################################################################



class GameView(arcade.View):
    """
    Main application class.
    """

    def __init__(self):
        super().__init__()

        # Background
        ## initalize all of your variables here
        ## Examples

        self.player = None
        self.all_sprite_list = None

    def setup(self):
        """Set up the game here. Call this function to restart the game."""
        self.all_sprite_list = arcade.SpriteList()
        self.player = My_Sprite("./images/lollipopRed.png", PLAYER_SCALING_FACTOR)
        self.player.center_x = 40
        self.player.center_y = 40
        self.player.change_x = 2
        self.player.change_y = 2
        ## you may set a lot of other sprite related values here
        self.all_sprite_list.append(self.player)

    def on_draw(self):
        """Render the screen."""

        # The clear method should always be called at the start of on_draw.
        # It clears the whole screen to whatever the background color is
        # set to. This ensures that you have a clean slate for drawing each
        # frame of the game.
        self.clear()
        self.all_sprite_list.draw()

        # Code to draw other things will go here


    def on_update(self, delta_time):
        """All the logic to move, and the game logic goes here. """

        self.all_sprite_list.update()
        ## you probably look for collision here


#################################################################################################

def main():
    """Main function"""
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, "Title")
    instruction_view = InstructionView()
    window.show_view(instruction_view)
    arcade.run()


if __name__ == "__main__":
    main()