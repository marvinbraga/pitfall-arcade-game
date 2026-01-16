import unittest
from src.world.builder import JungleScreenBuilder
from src.entities.factories import EnemyFactory

class TestGameDesign(unittest.TestCase):
    def test_enemy_factory(self):
        factory = EnemyFactory()
        scorpion = factory.create_enemy("scorpion", 100)
        self.assertEqual(scorpion.rect.x, 100)
        self.assertIsNotNone(scorpion.behavior)
        
    def test_screen_builder(self):
        builder = JungleScreenBuilder()
        builder.reset(1)
        builder.with_ground()
        builder.with_pit(200, 50)
        screen = builder.build()
        
        self.assertEqual(screen.screen_id, 1)
        # Check terrain elements count (ground + pit)
        self.assertEqual(len(screen.terrain_elements), 2)
        
if __name__ == '__main__':
    unittest.main()
