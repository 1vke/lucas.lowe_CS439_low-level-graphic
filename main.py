import pygame
import numpy as np
import math
import random

WIDTH, HEIGHT = 800, 600
TRIANGLE_COUNT = 900

class Triangle:
    def __init__(self, position, size, rotation_speed=0.01, scale_speed=2):
        """
        Initializes a Triangle object.

        Args:
            position (tuple): The (x, y) center position for the triangle.
            size (int): The base size of the triangle.
            rotation_speed (float): The speed at which the triangle rotates.
            scale_speed (float): The speed at which the triangle scales.
        """
        
        # Define base vertices around a (0,0) origin based on size
        # We add a 1 for homogeneous coordinates
        self.base_vertices = np.array([
            [-0.5 * size, -0.25 * size, 1],
            [0.5 * size, -0.25 * size, 1],
            [0, 0.5 * size, 1]
        ])
        self.position = np.array(position)
        self.angle = 0
        self.rotation_speed = rotation_speed
        self.scale_speed = scale_speed
        self.final_vertices = None

    def update(self):
        """
        Updates the triangle's state, calculating its new vertex positions.
        """

        # Create a scaling factor
        scale_factor = 1.0 + 0.5 * math.sin(self.angle * self.scale_speed)

        # Create transformation matrices
        scaling_matrix = np.array([
            [scale_factor, 0, 0],
            [0, scale_factor, 0],
            [0, 0, 1]
        ])
        rotation_matrix = np.array([
            [math.cos(self.angle), -math.sin(self.angle), 0],
            [math.sin(self.angle), math.cos(self.angle), 0],
            [0, 0, 1]
        ])

        # Combine scaling and rotation
        transformation_matrix = scaling_matrix @ rotation_matrix

        # Apply the combined transformation
        transformed_vertices = self.base_vertices @ transformation_matrix.T

        # Translate to the final position
        self.final_vertices = transformed_vertices[:, :2] + self.position

        # Update the angle for the next frame
        self.angle += self.rotation_speed

    def draw(self, screen):
        """
        Draws the triangle on the given screen.
        """
        
        if self.final_vertices is None:
            return

        # Create a color that cycles through the rainbow
        color = pygame.Color(0)
        hue = (self.angle * 180 / math.pi) % 360
        color.hsla = (hue, 100, 50, 100)

        pygame.draw.polygon(screen, color, self.final_vertices, 4)


def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Low-level Graphic Assignment")

    triangles = []
    for _ in range(TRIANGLE_COUNT):
        pos = (random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50))
        size = random.randint(10, 40)
        rot_speed = random.uniform(-0.05, 0.05)
        scale_speed = random.uniform(1, 5)
        triangles.append(Triangle(pos, size, rot_speed, scale_speed))

    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))

        # Iterate over the list to update and draw each triangle
        for triangle in triangles:
            triangle.update()
            triangle.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
