from abc import ABC, abstractmethod
import pygame
import random
from src.world.screen import Screen
from src.constants import SCREEN_WIDTH, GROUND_Y, COLOR_GROUND, COLOR_WATER, COLOR_BG
from src.entities.factories import StaticHazardFactory, EnemyFactory
from src.entities.treasure import Treasure
from src.entities.vine import Vine

class ScreenBuilder(ABC):
    @abstractmethod
    def reset(self, screen_id: int): pass
    @abstractmethod
    def with_ground(self): pass
    @abstractmethod
    def with_pit(self, x: int, width: int): pass
    @abstractmethod
    def with_water(self, x: int, width: int): pass
    @abstractmethod
    def with_fire(self, x: int): pass
    @abstractmethod
    def with_enemy(self, e_type: str, x: int): pass
    @abstractmethod
    def with_treasure(self, x: int): pass
    @abstractmethod
    def with_vine(self, x: int): pass
    @abstractmethod
    def build(self) -> Screen: pass

class JungleScreenBuilder(ScreenBuilder):
    def __init__(self):
        self.screen = None
        self.hazard_factory = StaticHazardFactory()
        self.enemy_factory = EnemyFactory()
        
    def reset(self, screen_id: int):
        self.screen = Screen(screen_id)
        
    def with_ground(self):
        self.screen.terrain_elements.append(
            ('ground', pygame.Rect(0, GROUND_Y, SCREEN_WIDTH, 150), COLOR_GROUND)
        )
        
    def with_pit(self, x: int, width: int):
        self.screen.terrain_elements.append(
            ('pit', pygame.Rect(x, GROUND_Y, width, 150), COLOR_BG)
        )
        
    def with_water(self, x: int, width: int):
        self.screen.terrain_elements.append(
            ('water', pygame.Rect(x, GROUND_Y + 10, width, 140), COLOR_WATER)
        )
        lake = self.hazard_factory.create_hazard("lake", x, width)
        self.screen.hazards.add(lake)

    def with_fire(self, x: int):
        fire = self.hazard_factory.create_hazard("fire", x)
        self.screen.hazards.add(fire)
    
    def with_enemy(self, e_type: str, x: int):
        enemy = self.enemy_factory.create_enemy(e_type, x)
        self.screen.entities.add(enemy)
        
    def with_treasure(self, x: int):
        # Randomize treasure type
        r = random.random()
        if r < 0.4: t_type, val = "money_bag", 2000
        elif r < 0.7: t_type, val = "silver", 3000
        elif r < 0.9: t_type, val = "gold", 4000
        else: t_type, val = "diamond", 5000
        
        treasure = Treasure(x, val, t_type)
        self.screen.entities.add(treasure)

    def with_vine(self, x: int):
        vine = Vine(x)
        self.screen.entities.add(vine)
        
    def build(self) -> Screen:
        result = self.screen
        self.screen = None
        return result

class ScreenDirector:
    def __init__(self, builder: ScreenBuilder):
        self.builder = builder
        
    def construct_screen(self, screen_id: int, screen_type: str):
        self.builder.reset(screen_id)
        self.builder.with_ground()
        
        # Consistent layout based on screen_id
        # Use local Random to avoid global state interference
        rng = random.Random(screen_id)
        
        if screen_type == "simple":
            # 60% chance of enemies
            if rng.random() > 0.4:
                # Randomize type and position
                enemy_x = rng.randint(400, 700)
                if rng.random() > 0.5:
                     self.builder.with_enemy("scorpion", enemy_x)
                else:
                     # Logs start from right
                     self.builder.with_enemy("log", rng.randint(700, 900))
            
            # 60% chance of treasure, random position
            if rng.random() > 0.4: 
                tx = rng.randint(200, 600)
                self.builder.with_treasure(tx)
            
        elif screen_type == "logs":
            # Randomize log spacing
            log1_x = rng.randint(600, 750)
            log2_x = log1_x + rng.randint(150, 300)
            self.builder.with_enemy("log", log1_x)
            self.builder.with_enemy("log", log2_x)
            
            if rng.random() > 0.5: 
                log3_x = log2_x + rng.randint(150, 300)
                self.builder.with_enemy("log", log3_x)
            
            if rng.random() > 0.7: self.builder.with_treasure(200)

        elif screen_type == "pit":
            # Vary pit position and width slightly
            pit_w = rng.randint(80, 160)
            pit_x = rng.randint(250, 500)
            
            self.builder.with_pit(pit_x, pit_w)
            
            # Vine logic
            if rng.random() > 0.3: 
                # Vine pivot usually centered over pit or offset
                vine_x = pit_x + pit_w // 2 + rng.randint(-20, 20)
                self.builder.with_vine(vine_x)
            
            if rng.random() > 0.5: 
                # Treasure on safe side
                safe_x = pit_x + pit_w + 50
                if safe_x < SCREEN_WIDTH - 50:
                    self.builder.with_treasure(safe_x)

        elif screen_type == "water":
            # Vary lake size
            lake_w = rng.randint(150, 300)
            lake_x = rng.randint(200, 450)
            self.builder.with_water(lake_x, lake_w)
            
            # Cobra guards
            cobra_x = lake_x + lake_w + rng.randint(20, 100)
            self.builder.with_enemy("cobra", cobra_x)
            
            # Vine is essential if lake is too wide to jump (approx > 100)
            if lake_w > 100 or rng.random() > 0.5: 
                vine_x = lake_x + lake_w // 2
                self.builder.with_vine(vine_x)

        elif screen_type == "fire":
            fire_x = rng.randint(300, 600)
            self.builder.with_fire(fire_x)
            
            if rng.random() > 0.5: 
                fire2_x = fire_x + rng.randint(100, 250)
                if fire2_x < SCREEN_WIDTH - 50:
                    self.builder.with_fire(fire2_x)
                    
            if rng.random() > 0.4: self.builder.with_treasure(rng.randint(100, fire_x - 50))

        elif screen_type == "crocs":
            # Lake with crocs
            lake_w = rng.randint(250, 450)
            lake_x = rng.randint(150, 350)
            self.builder.with_water(lake_x, lake_w)
            
            # Add Crocs evenly spaced
            num_crocs = 3
            spacing = lake_w // (num_crocs + 1)
            for i in range(num_crocs):
                cx = lake_x + spacing * (i + 1)
                self.builder.with_enemy("crocodile", cx)
            
            self.builder.with_vine(lake_x + lake_w // 2)
            # High reward
            self.builder.with_treasure(lake_x + lake_w + 50)
            
        return self.builder.build()