# core/hardware_visualization.py
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from typing import List, Tuple

def create_hardware_layout(qubit_count: int = 5, connectivity: List[Tuple[int, int]] = None) -> plt.Figure:
    """
    Create a 2D visualization of a quantum hardware layout.
    
    Parameters:
    qubit_count (int): Number of qubits to display
    connectivity (List[Tuple[int, int]]): List of connected qubit pairs
    
    Returns:
    matplotlib.figure.Figure: The generated hardware layout visualization
    """
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(10, 8))
    fig.patch.set_alpha(0)  # Make figure background transparent
    
    # Set up the plot area
    ax.set_xlim(-1, 5)
    ax.set_ylim(-1, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Default connectivity for a linear chain if not provided
    if connectivity is None:
        connectivity = [(i, i+1) for i in range(qubit_count-1)]
    
    # Define qubit positions (for a simple 2x3 grid)
    qubit_positions = {
        0: (0, 0),
        1: (1, 0),
        2: (2, 0),
        3: (0, 1),
        4: (1, 1),
        5: (2, 1),
        6: (0, 2),
        7: (1, 2),
        8: (2, 2)
    }
    
    # Draw connections between qubits
    for q1, q2 in connectivity:
        if q1 in qubit_positions and q2 in qubit_positions:
            x1, y1 = qubit_positions[q1]
            x2, y2 = qubit_positions[q2]
            ax.plot([x1, x2], [y1, y2], color='lightgray', linewidth=3, zorder=1)
    
    # Draw qubits
    for i in range(min(qubit_count, 9)):  # Max 9 qubits for this visualization
        if i in qubit_positions:
            x, y = qubit_positions[i]
            
            # Draw qubit circle
            qubit_circle = patches.Circle((x, y), 0.3, linewidth=2, 
                                         edgecolor='darkblue', facecolor='lightblue', zorder=2)
            ax.add_patch(qubit_circle)
            
            # Add qubit label
            ax.text(x, y, str(i), fontsize=14, ha='center', va='center', 
                   weight='bold', color='darkblue', zorder=3)
    
    # Add title
    ax.text(1, 3.5, "Quantum Processor Layout", fontsize=16, ha='center', va='center', 
           weight='bold')
    
    # Add legend
    legend_x, legend_y = 3.5, 0.5
    ax.text(legend_x, legend_y + 1, "Legend:", fontsize=12, ha='center', va='center', 
           weight='bold')
    
    # Qubit legend
    qubit_circle = patches.Circle((legend_x - 0.3, legend_y), 0.2, linewidth=2, 
                                 edgecolor='darkblue', facecolor='lightblue')
    ax.add_patch(qubit_circle)
    ax.text(legend_x + 0.3, legend_y, "Qubit", fontsize=10, ha='center', va='center')
    
    # Connection legend
    ax.plot([legend_x - 0.3, legend_x + 0.3], [legend_y - 0.5, legend_y - 0.5], 
           color='lightgray', linewidth=3)
    ax.text(legend_x, legend_y - 0.5, "Connection", fontsize=10, ha='center', va='center')
    
    plt.tight_layout()
    return fig

def create_qubit_connectivity_map(operations: List[List], current_qubit: int = 0) -> plt.Figure:
    """
    Create a visualization showing qubit connectivity and current operations.
    
    Parameters:
    operations (List[List]): List of operations applied to qubits
    current_qubit (int): Currently active qubit
    
    Returns:
    matplotlib.figure.Figure: The generated connectivity map
    """
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(8, 6))
    fig.patch.set_alpha(0)  # Make figure background transparent
    
    # Set up the plot area
    ax.set_xlim(-1, 4)
    ax.set_ylim(-1, 3)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Define qubit positions (for a simple 2x2 grid)
    qubit_positions = {
        0: (0, 0),
        1: (2, 0),
        2: (0, 2),
        3: (2, 2)
    }
    
    # Draw connections between qubits
    connections = [(0, 1), (0, 2), (1, 3), (2, 3)]
    for q1, q2 in connections:
        if q1 in qubit_positions and q2 in qubit_positions:
            x1, y1 = qubit_positions[q1]
            x2, y2 = qubit_positions[q2]
            ax.plot([x1, x2], [y1, y2], color='lightgray', linewidth=3, zorder=1)
    
    # Draw qubits
    for i in range(4):
        if i in qubit_positions:
            x, y = qubit_positions[i]
            
            # Determine qubit color based on activity
            if i == current_qubit:
                facecolor = 'yellow'  # Highlight current qubit
            else:
                facecolor = 'lightblue'
            
            # Draw qubit circle
            qubit_circle = patches.Circle((x, y), 0.3, linewidth=2, 
                                         edgecolor='darkblue', facecolor=facecolor, zorder=2)
            ax.add_patch(qubit_circle)
            
            # Add qubit label
            ax.text(x, y, str(i), fontsize=14, ha='center', va='center', 
                   weight='bold', color='darkblue', zorder=3)
    
    # Add title
    ax.text(1, 2.7, "Qubit Connectivity Map", fontsize=16, ha='center', va='center', 
           weight='bold')
    
    plt.tight_layout()
    return fig