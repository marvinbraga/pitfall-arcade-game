import pygame
from typing import Dict, Optional

class AssetManager:
    """
    Singleton class to manage loading and caching of assets (images, sounds, fonts).
    """
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AssetManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._images: Dict[str, pygame.Surface] = {}
        self._sounds: Dict[str, pygame.mixer.Sound] = {}
        self._fonts: Dict[str, pygame.font.Font] = {}
        self._initialized = True
        
    def load_image(self, name: str, path: str) -> pygame.Surface:
        if name not in self._images:
            try:
                surface = pygame.image.load(path).convert_alpha()
                self._images[name] = surface
            except FileNotFoundError:
                print(f"Error: Image not found at {path}")
                # Return a placeholder surface (magenta square)
                surface = pygame.Surface((32, 32))
                surface.fill((255, 0, 255))
                self._images[name] = surface
        return self._images[name]
    
    def get_image(self, name: str) -> Optional[pygame.Surface]:
        return self._images.get(name)
        
    def load_sound(self, name: str, path: str) -> pygame.mixer.Sound:
        if name not in self._sounds:
            try:
                self._sounds[name] = pygame.mixer.Sound(path)
            except FileNotFoundError:
                print(f"Error: Sound not found at {path}")
                # Create empty dummy sound to avoid crashes
                self._sounds[name] = pygame.mixer.Sound(buffer=bytearray([0]*100))
        return self._sounds[name]

    def get_sound(self, name: str) -> Optional[pygame.mixer.Sound]:
        return self._sounds.get(name)
        
    def load_font(self, name: str, path: str, size: int) -> pygame.font.Font:
        key = f"{name}_{size}"
        if key not in self._fonts:
            try:
                self._fonts[key] = pygame.font.Font(path, size)
            except FileNotFoundError:
                print(f"Error: Font not found at {path}, using default.")
                self._fonts[key] = pygame.font.SysFont("arial", size)
        return self._fonts[key]
