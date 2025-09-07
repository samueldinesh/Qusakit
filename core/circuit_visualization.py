# core/circuit_visualization.py
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from typing import List, Tuple, Any

def create_circuit_diagram(operations: List[List[Any]], initial_state: str = "0") -> plt.Figure:
    """
    Generate a circuit diagram visualization from a list of operations.
    
    Parameters:
    operations (List[List[Any]]): List of operations, each operation is a list where
                                  the first element is the gate name and subsequent
                                  elements are parameters.
    initial_state (str): Initial state of the qubit ("0", "1", "+", or "-")
    
    Returns:
    matplotlib.figure.Figure: The generated circuit diagram
    """
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(max(10, len(operations) * 1.8), 4))
    fig.patch.set_alpha(0)  # Make figure background transparent
    
    # Set up the plot area
    ax.set_xlim(-1.5, max(6, len(operations) + 2))
    ax.set_ylim(-1.5, 2.5)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Draw the qubit line with a thicker line
    ax.plot([-1, len(operations) + 1], [0, 0], color='black', linewidth=3)
    
    # Draw initial state with a box
    state_rect = patches.Rectangle(
        (-1.4, -0.3), 0.8, 0.6,
        linewidth=1, edgecolor='black', facecolor='lightyellow'
    )
    ax.add_patch(state_rect)
    ax.text(-1, 0, f"|{initial_state}⟩", fontsize=16, ha='center', va='center', weight='bold')
    
    # Draw operations
    for i, op in enumerate(operations):
        x_pos = i
        gate_name = op[0]
        param = op[1] if len(op) > 1 else None
        
        # Draw gate box with different colors for different gate types
        gate_color = 'white'
        text_color = 'black'
        
        if gate_name in ['H']:
            gate_color = 'lightblue'
        elif gate_name in ['X']:
            gate_color = 'lightcoral'
        elif gate_name in ['Y']:
            gate_color = 'lightgreen'
        elif gate_name in ['Z']:
            gate_color = 'lightpink'
        elif gate_name in ['S', 'T']:
            gate_color = 'lightgray'
        elif gate_name == 'Rz':
            gate_color = 'lightcyan'
        
        # Draw gate box
        if gate_name in ['H', 'X', 'Y', 'Z', 'S', 'T']:
            # Single qubit gates
            gate_rect = patches.Rectangle(
                (x_pos - 0.4, -0.4), 0.8, 0.8,
                linewidth=2, edgecolor='black', facecolor=gate_color
            )
            ax.add_patch(gate_rect)
            ax.text(x_pos, 0, gate_name, fontsize=14, ha='center', va='center',
                   weight='bold', color=text_color)
        elif gate_name == 'Rz':
            # Parameterized rotation gate
            gate_rect = patches.Rectangle(
                (x_pos - 0.5, -0.4), 1.0, 0.8,
                linewidth=2, edgecolor='black', facecolor=gate_color
            )
            ax.add_patch(gate_rect)
            ax.text(x_pos, 0.25, gate_name, fontsize=12, ha='center', va='center',
                   weight='bold', color=text_color)
            if param is not None:
                ax.text(x_pos, -0.25, f"{param:.2f}", fontsize=10, ha='center', va='center',
                       color=text_color)
        
        # Draw vertical line from qubit to gate
        ax.plot([x_pos, x_pos], [-0.4, 0.4], color='black', linewidth=1)
    
    # Add measurement symbol at the end
    measure_x = len(operations) + 0.5
    measure_circle = patches.Circle((measure_x, 0), 0.3, linewidth=2,
                                   edgecolor='black', facecolor='white')
    ax.add_patch(measure_circle)
    ax.plot([measure_x-0.2, measure_x+0.2], [0.2, -0.2], color='black', linewidth=2)
    ax.text(measure_x, -0.5, "M", fontsize=14, ha='center', va='center', weight='bold')
    
    # Add labels
    ax.text(-1, -1, "Input", fontsize=12, ha='center', va='center')
    ax.text(measure_x, -1, "Output", fontsize=12, ha='center', va='center')
    
    plt.tight_layout()
    return fig

def export_circuit_diagram(fig: plt.Figure, filename: str, format: str = 'png') -> None:
    """
    Export the circuit diagram to a file.
    
    Parameters:
    fig (matplotlib.figure.Figure): The circuit diagram figure
    filename (str): The output filename
    format (str): The output format ('png', 'svg', 'pdf')
    """
    fig.savefig(filename, format=format, bbox_inches='tight', dpi=300, transparent=True)