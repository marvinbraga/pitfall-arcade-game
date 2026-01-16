from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def on_notify(self, event_name: str, event_data: dict) -> None:
        pass

class Subject(ABC):
    def __init__(self):
        self._observers = []
        
    def add_observer(self, observer: Observer):
        if observer not in self._observers:
            self._observers.append(observer)
            
    def remove_observer(self, observer: Observer):
        if observer in self._observers:
            self._observers.remove(observer)
            
    def notify(self, event_name: str, event_data: dict):
        for observer in self._observers:
            observer.on_notify(event_name, event_data)
