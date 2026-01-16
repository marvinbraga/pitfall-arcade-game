from abc import ABC, abstractmethod
import pygame
from src.constants import PLAYER_SPEED, JUMP_SPEED, GRAVITY, LADDER_SPEED

class MovementStrategy(ABC):
    @abstractmethod
    def move(self, entity, dt: float) -> None:
        pass
    
    @abstractmethod
    def handle_input(self, entity, keys) -> None:
        pass

class GroundMovementStrategy(MovementStrategy):
    """Base strategy for ground movements to dedup input logic"""
    def check_jump(self, entity, keys):
        if keys[pygame.K_SPACE] and entity.on_ground:
            entity.velocity.y = JUMP_SPEED
            entity.set_strategy(entity.jump_strategy)
            entity.on_ground = False
            
            from src.utils.asset_manager import AssetManager
            AssetManager().load_sound("jump", "assets/sounds/jump.wav").play()

class StandStrategy(GroundMovementStrategy):
    def move(self, entity, dt: float) -> None:
        entity.velocity.x = 0
        if not entity.on_ground:
            entity.velocity.y += GRAVITY * dt
        else:
            entity.velocity.y = 0

    def handle_input(self, entity, keys) -> None:
        self.check_jump(entity, keys)
        if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]:
            entity.set_strategy(entity.run_strategy)
        # TODO: Add Ladder interaction check here

class RunStrategy(GroundMovementStrategy):
    def move(self, entity, dt: float) -> None:
        if not entity.on_ground:
            entity.velocity.y += GRAVITY * dt
        else:
            entity.velocity.y = 0

    def handle_input(self, entity, keys) -> None:
        if keys[pygame.K_LEFT]:
            entity.velocity.x = -PLAYER_SPEED
        elif keys[pygame.K_RIGHT]:
            entity.velocity.x = PLAYER_SPEED
        else:
            entity.velocity.x = 0
            entity.set_strategy(entity.stand_strategy)
            
        self.check_jump(entity, keys)

class JumpStrategy(MovementStrategy):
    def move(self, entity, dt: float) -> None:
        entity.velocity.y += GRAVITY * dt

    def handle_input(self, entity, keys) -> None:
        if entity.on_ground:
            entity.set_strategy(entity.run_strategy if entity.velocity.x != 0 else entity.stand_strategy)

class SwingStrategy(MovementStrategy):
    def __init__(self, vine_entity):
        self.vine = vine_entity
        self.angle = 0.0
        
    def move(self, entity, dt: float) -> None:
        # Complex pendulum physics would go here
        # For prototype: Match entity pos to vine tip pos
        # Requires Vine entity updates to calculation position
        vine_pos = self.vine.get_tip_position()
        entity.position.x = vine_pos[0] - entity.rect.width / 2
        entity.position.y = vine_pos[1] - entity.rect.height / 2
        entity.velocity = pygame.Vector2(0,0)

    def handle_input(self, entity, keys) -> None:
        if keys[pygame.K_DOWN]:
            # Let go
            entity.set_strategy(entity.jump_strategy)
            
            # Determine direction based on vine angle
            # If angle > 0 (right side), launch right. Else left.
            direction = 1 if self.vine.angle > 0 else -1
            
            # If we are almost vertical, rely on key overrides if pressed?
            # Or just momentum. Let's stick to angle for simplicity.
            entity.velocity.x = 300 * direction
            entity.velocity.y = 0 # Horizontal launch