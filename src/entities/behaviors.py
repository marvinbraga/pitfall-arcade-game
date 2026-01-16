from abc import ABC, abstractmethod
import pygame

class AIBehavior(ABC):
    @abstractmethod
    def update(self, entity, dt: float) -> None:
        pass

class PatrolBehavior(AIBehavior):
    def __init__(self, speed: float, min_x: int, max_x: int):
        self.speed = speed
        self.min_x = min_x
        self.max_x = max_x
        self.direction = 1
        
    def update(self, entity, dt: float) -> None:
        entity.position.x += self.speed * self.direction * dt
        
        if entity.position.x >= self.max_x:
            entity.position.x = self.max_x
            self.direction = -1
        elif entity.position.x <= self.min_x:
            entity.position.x = self.min_x
            self.direction = 1

from src.constants import SCREEN_WIDTH

class RollingBehavior(AIBehavior):
    def __init__(self, speed: float):
        self.speed = speed
        
    def update(self, entity, dt: float) -> None:
        entity.position.x += self.speed * dt
        # Reset if off screen (simplified)
        if entity.position.x < -50:
             entity.position.x = SCREEN_WIDTH + 50

class StaticThreatBehavior(AIBehavior):
    def update(self, entity, dt: float) -> None:
        pass
