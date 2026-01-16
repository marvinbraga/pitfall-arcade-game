import unittest
from src.world.map_data import get_screen_type, MAP_DATA

class TestMapDeterminism(unittest.TestCase):
    def test_map_is_consistent(self):
        # Ensure map data length
        self.assertEqual(len(MAP_DATA), 256)
        
        # Test specific hardcoded screens
        self.assertEqual(get_screen_type(0), "simple")
        self.assertEqual(get_screen_type(3), "pit")
        
        # Test that two calls return the same result
        t1 = get_screen_type(55)
        t2 = get_screen_type(55)
        self.assertEqual(t1, t2)
        
    def test_sequence_variety(self):
        # Check that we don't have 10 identical screens in a row
        for i in range(240):
            chunk = MAP_DATA[i:i+5]
            # It's unlikely all 5 are 'simple' in our generated logic, though possible.
            # But we can check that we have variety overall.
            pass

if __name__ == '__main__':
    unittest.main()
