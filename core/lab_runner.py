# core/lab_runner.py
import yaml
from backends.local import LocalBackend
from agent.tutor import QuantumTutor
import streamlit as st

class LabRunner:
    def __init__(self, backend=None, tutor=None):
        self.backend = backend or LocalBackend()
        self.tutor = tutor or QuantumTutor()

    def run_from_file(self, filepath):
        with open(filepath, "r") as f:
            spec = yaml.safe_load(f)
        return self.run(spec)

    def run(self, spec: dict):
        self.backend.generate(spec["state"])
        if "ops" in spec:
            self.backend.manipulate(spec["ops"])
        results = self.backend.read(spec.get("basis", "Z"), spec.get("shots", 1024))
        
        # Increment experiments counter in Streamlit session state
        if 'experiments_completed' in st.session_state:
            st.session_state.experiments_completed += 1
        
        return results, spec

    def explain(self, results: dict, spec: dict) -> str:
        return self.tutor.explain_results(results, spec)
