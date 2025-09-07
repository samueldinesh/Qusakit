# backends/local.py
import numpy as np
from core.backend import Backend

class LocalBackend(Backend):
    def __init__(self):
        self.state = np.array([1, 0], dtype=complex)  # |0>
        self._gates = {
            "H": (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex),
            "X": np.array([[0, 1], [1, 0]], dtype=complex),
            "Y": np.array([[0, -1j], [1j, 0]], dtype=complex),
            "Z": np.array([[1, 0], [0, -1]], dtype=complex),
            "S": np.array([[1, 0], [0, 1j]], dtype=complex),
            "T": np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex),
        }

    def generate(self, state: str):
        if state == "0":
            self.state = np.array([1, 0], dtype=complex)
        elif state == "1":
            self.state = np.array([0, 1], dtype=complex)
        elif state == "+":
            self.state = (1 / np.sqrt(2)) * np.array([1, 1], dtype=complex)
        elif state == "-":
            self.state = (1 / np.sqrt(2)) * np.array([1, -1], dtype=complex)
        else:
            raise ValueError(f"Unknown state '{state}'")

    def manipulate(self, ops: list):
        for op_spec in ops:
            if not isinstance(op_spec, list) or not (1 <= len(op_spec) <= 2):
                raise ValueError(f"Invalid operation format: {op_spec}")

            gate_name = op_spec[0]
            param = op_spec[1] if len(op_spec) == 2 else None

            # Handle non-parameterized gates from the _gates dictionary
            if gate_name in self._gates:
                if param is not None:
                    raise ValueError(f"Gate '{gate_name}' is non-parameterized but received parameter '{param}'")
                self.state = self._gates[gate_name] @ self.state
            # Handle parameterized gates
            elif gate_name == "Rz":
                if param is None:
                    raise ValueError(f"Gate 'Rz' requires a parameter, but none was given.")
                theta = float(param)
                rz_matrix = np.array(
                    [[np.exp(-1j * theta / 2), 0], [0, np.exp(1j * theta / 2)]],
                    dtype=complex,
                )
                self.state = rz_matrix @ self.state
            else:
                raise ValueError(f"Unknown gate '{gate_name}'")

    def read(self, basis="Z", shots=1024):
        if basis == "Z":
            probs = np.abs(self.state) ** 2
        elif basis == "X":
            new_state = self._gates["H"] @ self.state
            probs = np.abs(new_state) ** 2
        elif basis == "Y":
            # To measure in Y basis, we apply a change of basis transformation
            # that is equivalent to rotating by -pi/2 around the Y-axis.
            u_y_dag = (1 / np.sqrt(2)) * np.array([[1, -1j], [1, 1j]], dtype=complex)
            new_state = u_y_dag @ self.state
            probs = np.abs(new_state) ** 2
        else:
            raise ValueError(f"Unsupported basis '{basis}'")

        probs /= np.sum(probs)  # Normalize to account for float precision errors
        outcomes = np.random.choice([0, 1], p=probs, size=shots)
        unique, counts = np.unique(outcomes, return_counts=True)
        results = {0: 0, 1: 0}
        results.update(dict(zip(unique, counts)))
        return {k: int(v) for k, v in results.items()}

    def metrics(self) -> dict:
        """Local backend has no specific metrics to report."""
        return {}
