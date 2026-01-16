from abc import ABC, abstractmethod
import pygame

class Updatable(ABC):
    """Interface for entities that need to be updated every frame."""
    
    @abstractmethod
    def update(self, dt: float) -> None:
        """
        Update the state of the entity.
        :param dt: Delta time in seconds since the last frame.
        """
        pass

class Renderable(ABC):
    """Interface for entities that need to be rendered to the screen."""
    
    @abstractmethod
    def render(self, surface: pygame.Surface) -> None:
        """
        Render the entity onto the given surface.
        :param surface: The pygame Surface to draw on.
        """
        pass

class GameState(Updatable, Renderable):
    """Base class for different game states (Menu, Playing, GameOver)."""
    
    @abstractmethod
    def enter(self) -> None:
        pass
    
    @abstractmethod
    def exit(self) -> None:
        pass

    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> None:
        pass
