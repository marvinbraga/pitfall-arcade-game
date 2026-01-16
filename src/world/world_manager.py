import pygame
from src.constants import GROUND_Y, SCREEN_HEIGHT

class WorldManager:
    def __init__(self):
        from src.world.builder import JungleScreenBuilder, ScreenDirector
        self.builder = JungleScreenBuilder()
        self.director = ScreenDirector(self.builder)
        self.current_screen_id = 0
        self.current_screen = None
        self.load_screen(0)
        
    def load_screen(self, screen_id: int):
        self.current_screen_id = screen_id
        from src.world.map_data import get_screen_type
        screen_type = get_screen_type(screen_id)
        
        self.current_screen = self.director.construct_screen(screen_id, screen_type)
        
        from src.core.events import GameEvents
        GameEvents().notify("SCREEN_CHANGED", {"screen_id": screen_id})
            
    def switch_screen(self, direction: int):
        new_id = (self.current_screen_id + direction) % 256
        self.load_screen(new_id)
        
    def update(self, dt: float):
        if self.current_screen:
            self.current_screen.update(dt)
            
    def render(self, surface):
        if self.current_screen:
            self.current_screen.render(surface)

    def check_collisions(self, player):
        """
        Centralized collision logic.
        Returns True if player should stop updating (e.g. died), False otherwise.
        """
        if not self.current_screen: return False
        
        # 1. Hazards
        hits = pygame.sprite.spritecollide(player, self.current_screen.hazards, False)
        for hazard in hits:
            hazard.on_collision(player)
            if player.is_dead: return True
            
        # 2. Entities (Enemies, Treasure, Vines)
        hits = pygame.sprite.spritecollide(player, self.current_screen.entities, False)
        for entity in hits:
             if hasattr(entity, 'on_collision'):
                 entity.on_collision(player)
                 if player.is_dead: return True
        
        # 3. Ground / Terrain
        # This determines if we are on_ground or falling
        player_center = player.rect.centerx
        foot_y = player.rect.bottom
        
        if foot_y >= GROUND_Y:
            is_over_gap = False
            for etype, rect, _ in self.current_screen.terrain_elements:
                # Pits and Water act as Gaps in the floor
                if etype in ('pit', 'water'):
                    if rect.left < player_center < rect.right:
                        is_over_gap = True
                        break
            
            if is_over_gap:
                player.on_ground = False
                # Death by pit fall
                if player.position.y > SCREEN_HEIGHT + 50:
                    player.die()
                    return True
            else:
                player.on_ground = True
                player.velocity.y = 0
                player.position.y = GROUND_Y - player.rect.height
                player.rect.bottom = GROUND_Y
        else:
            player.on_ground = False
            
        return False