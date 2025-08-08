import pygame
from circleshape import *
from constants import *
from shot import *
class Player(CircleShape):
    def __init__(self, x, y,):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.player_shot_timer = 0
# in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * (self.radius / 1.5)
        a = self.position + forward * self.radius # type: ignore
        b = self.position - forward * self.radius - right # type: ignore
        c = self.position - forward * self.radius + right # type: ignore

        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def rotate(self,dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self,dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def shoot(self):
        try:
            new_shot = Shot(self.position[0], self.position[1])
            shot_velocity = pygame.Vector2(0,1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
            new_shot.velocity += shot_velocity
            print(f"{new_shot.position} and velocty {new_shot.velocity}")
            print("finished shooot")
        except:
            print("failed")

    def update(self, dt):
        self.player_shot_timer -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            print(self.position)
            self.rotate(dt*-1)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt*-1)
        if keys[pygame.K_SPACE]:
            if self.player_shot_timer < 0:
                self.shoot()
                self.player_shot_timer = PLAYER_SHOOT_COOLDOWN




