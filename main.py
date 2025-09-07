# main.py
import sys
from core.lab_runner import LabRunner

if __name__ == "__main__":
    if len(sys.argv) > 1:
        lab_file = sys.argv[1]
    else:
        # You can set a default lab to run if none is provided
        lab_file = "labs/hadamard_identity.yaml"
        print(f"Usage: python main.py <path_to_lab_file>")
        print(f"No lab file specified. Running default: {lab_file}\n")

    runner = LabRunner()
    try:
        results, spec = runner.run_from_file(lab_file)
        print(f"Running lab: {lab_file}")
        print("Experiment Results:", results)

        explanation = runner.explain(results, spec)
        print("\n--- Tutor's Explanation ---")
        print(explanation)
    except FileNotFoundError:
        print(f"Error: Lab file not found at '{lab_file}'")
    except Exception as e:
        print(f"An error occurred while running the lab: {e}")
