from src.core.observer import Subject

class GameEvents(Subject):
    """Singleton Event Manager"""
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(GameEvents, cls).__new__(cls)
            cls._instance.__init__()
        return cls._instance
        
    def __init__(self):
        if hasattr(self, '_initialized'): return
        super().__init__()
        self._initialized = True
