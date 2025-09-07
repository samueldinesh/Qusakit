# core/backend.py
from abc import ABC, abstractmethod

class Backend(ABC):
    @abstractmethod
    def generate(self, state: str):
        """Prepare |0>, |1>, |+>, |->, or custom vector"""
        pass

    @abstractmethod
    def manipulate(self, ops: list):
        """Apply gates: ['H'], ['X'], ['Rz', theta], etc."""
        pass

    @abstractmethod
    def read(self, basis: str = "Z", shots: int = 1024):
        """Measure in basis (Z/X/Y), return counts dict"""
        pass

    @abstractmethod
    def metrics(self) -> dict:
        """Optional: backend-specific info (latency, fidelity, etc.)"""
        return {}
