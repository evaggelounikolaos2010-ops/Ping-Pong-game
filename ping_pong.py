#Classes
class GameSprite(sprite.Sprite):
    def __init__(self, color, player_x, player_y, player_speed, player_width, player_height):
        super().__init__()


class BallSprite(sprite.Sprite):
    def __init__(self, ball_image, ball_x, ball_y, ball_width, ball_height):
        super().__init__()
        self.image = transform.scale(image.load(ball_image), (ball_width, ball_height))
        self.rect = self.image.get_rect()
        self.rect.x = ball_x
        self.rect.y = ball_y


    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
