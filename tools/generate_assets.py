import pygame
import os
import random

# Create directory
ASSETS_DIR = "assets/images"
os.makedirs(ASSETS_DIR, exist_ok=True)

pygame.init()

def save_surface(surface, name):
    pygame.image.save(surface, os.path.join(ASSETS_DIR, name))
    print(f"Generated {name}")

def create_pixel_art(width, height, palette, pixels, scale=4):
    surf = pygame.Surface((width, height), pygame.SRCALPHA)
    for y, row in enumerate(pixels):
        for x, char in enumerate(row):
            if char in palette:
                surf.set_at((x, y), palette[char])
    if scale > 1:
        return pygame.transform.scale(surf, (width * scale, height * scale))
    return surf

def create_noise_texture(width, height, base_color, noise_color, density=0.2):
    surf = pygame.Surface((width, height))
    surf.fill(base_color)
    for _ in range(int(width * height * density)):
        x = random.randint(0, width - 1)
        y = random.randint(0, height - 1)
        surf.set_at((x, y), noise_color)
    return surf

# --- COLORS ---
T = (0, 0, 0, 0)
H_SKIN = (255, 180, 140)
H_GREEN = (50, 160, 50)
H_DARK = (30, 100, 30)
# Ground
G_BASE = (160, 130, 60)
G_DARK = (130, 100, 40)
G_GRASS = (80, 180, 40)
# Tree
T_TRUNK = (100, 70, 30)
T_BARK = (80, 50, 20)
T_LEAF_1 = (40, 120, 40)
T_LEAF_2 = (60, 160, 60)

# --- ENTITIES (Harry, Enemies) ---
# Re-using previous logic for Harry/Enemies but ensuring they exist
harry_palette = {'G': H_GREEN, 'D': H_DARK, 'S': H_SKIN, '.': T}
harry_pixels = ["........","........","..GGG...","..GSG...","..GDG...","..GGG...","..S.S...","..S.S...","..D.D..."]
save_surface(create_pixel_art(8, 9, harry_palette, harry_pixels, scale=4), "harry_idle.png")

harry_run1 = ["........","........","..GGG...","..GSG...","G.GDG...",".GGGG...","..S.S...",".S...S..","D.....D."]
save_surface(create_pixel_art(8, 9, harry_palette, harry_run1, scale=4), "harry_run1.png")

harry_run2 = ["........","........","..GGG...","..GSG...","..GDG.G.","..GGGG..","..S.S...","..S.S...","..D.D..."]
save_surface(create_pixel_art(8, 9, harry_palette, harry_run2, scale=4), "harry_run2.png")

# Log
log_palette = {'L': (160, 100, 50), 'D': (100, 60, 20), '.': T}
log_pixels = [".DDDDDD.","DLDLDLDL","DLDLDLDL","DLDLDLDL","DLDLDLDL",".DDDDDD."]
save_surface(create_pixel_art(8, 6, log_palette, log_pixels, scale=4), "log.png")

# Scorpion, Cobra, Croc (Keep previous or simplistic re-gen)
scorp_palette = {'W': (240, 240, 240), 'B': (20, 20, 20), '.': T}
scorp_pixels = [".......B","W.....W.","BWWWWWB.","W.W.W...","W.W.W..."]
save_surface(create_pixel_art(8, 5, scorp_palette, scorp_pixels, scale=4), "scorpion.png")

cobra_palette = {'G': (0, 160, 0), 'L': (50, 200, 50), 'E': (255, 50, 50), '.': T}
cobra_pixels = ["....LLL.","...L.EL.","...G....","...G....","..GGG...",".G...G.."]
save_surface(create_pixel_art(8, 6, cobra_palette, cobra_pixels, scale=4), "cobra.png")

croc_palette = {'G': (40, 140, 40), 'E': (255, 255, 200), 'M': (200, 50, 50), '.': T}
croc_pixels = [".......G",".G...GG.","GGGGGG..",".GGGGG..","..G..G.."]
save_surface(create_pixel_art(8, 5, croc_palette, croc_pixels, scale=4), "crocodile.png")

# Treasure (Gold)
gold_palette = {'Y': (255, 215, 0), 'L': (255, 255, 200), '.': T}
gold_pixels = [".YYYYYY.","YLLLLLYY","YLYYYYYY","YYYYYYYY",".YYYYYY."]
save_surface(create_pixel_art(8, 5, gold_palette, gold_pixels, scale=4), "treasure_gold.png")

# Wall
wall_palette = {'B': (160, 60, 30), 'M': (100, 40, 20)}
wall_pixels = ["MBMBMBMB","BMBMBMBM","MBMBMBMB","BMBMBMBM","MBMBMBMB","BMBMBMBM","MBMBMBMB","BMBMBMBM"]
save_surface(create_pixel_art(8, 8, wall_palette, wall_pixels, scale=4), "wall.png")


# --- NEW TEXTURES ---

# 1. GROUND TEXTURE (Dirt with noise)
# 32x32 block that we can tile
ground_surf = create_noise_texture(32, 32, G_BASE, G_DARK, 0.3)
# Add a grass strip at the top
pygame.draw.rect(ground_surf, G_GRASS, (0, 0, 32, 6))
# Add random lighter grass pixels
for _ in range(10):
    x = random.randint(0, 31)
    y = random.randint(0, 5)
    ground_surf.set_at((x, y), (100, 220, 60))
pygame.image.save(ground_surf, os.path.join(ASSETS_DIR, "ground_tex.png"))
print("Generated ground_tex.png")

# 2. TREE TRUNK TEXTURE
trunk_surf = create_noise_texture(32, 128, T_TRUNK, T_BARK, 0.2)
# Add vertical lines for bark feel
for x in range(0, 32, 4):
    pygame.draw.line(trunk_surf, T_BARK, (x, 0), (x, 128), 1)
pygame.image.save(trunk_surf, os.path.join(ASSETS_DIR, "tree_trunk.png"))
print("Generated tree_trunk.png")

# 3. TREE CANOPY (Leaves)
leaves_surf = create_noise_texture(64, 64, T_LEAF_1, T_LEAF_2, 0.4)
pygame.image.save(leaves_surf, os.path.join(ASSETS_DIR, "tree_leaves.png"))
print("Generated tree_leaves.png")

# 4. ANIMATED WATER (2 Frames)
water_palette = {'B': (45, 80, 160), 'L': (80, 120, 200), 'W': (200, 220, 255)}
# Frame 1
water_pixels_1 = [
    "BLBLBLBL",
    "LBLBLBLB",
    "BLBLBLBL",
    "LBLBLBLB"
]
save_surface(create_pixel_art(8, 4, water_palette, water_pixels_1, scale=4), "water_1.png")

# Frame 2 (Shifted)
water_pixels_2 = [
    "LBLBLBLB",
    "BLBLBLBL",
    "LBLBLBLB",
    "BLBLBLBL"
]
save_surface(create_pixel_art(8, 4, water_palette, water_pixels_2, scale=4), "water_2.png")

print("Visuals upgrade complete.")
