# core/animation.py
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
from typing import List, Tuple, Any
from core.backend import Backend
from backends.local import LocalBackend

def create_state_evolution_animation(operations: List[List[Any]], 
                                   initial_state: str = "0") -> plt.Figure:
    """
    Create an animation showing the evolution of quantum state through operations.
    
    Parameters:
    operations (List[List[Any]]): List of operations to apply
    initial_state (str): Initial state ("0", "1", "+", or "-")
    
    Returns:
    matplotlib.animation.FuncAnimation: The generated animation
    """
    # Create backend for simulation
    backend = LocalBackend()
    backend.generate(initial_state)
    
    # Store states at each step
    states = [backend.state.copy()]
    state_labels = [f"|{initial_state}⟩"]
    
    # Apply operations and store states
    for i, op in enumerate(operations):
        backend.manipulate([op])
        states.append(backend.state.copy())
        gate_name = op[0]
        param = op[1] if len(op) > 1 else None
        if param is not None:
            state_labels.append(f"{gate_name}({param:.2f})")
        else:
            state_labels.append(gate_name)
    
    # Create figure for animation
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_alpha(0)
    
    # Animation function
    def animate(frame):
        # Clear axes
        ax1.clear()
        ax2.clear()
        
        # Get current state
        current_state = states[frame]
        
        # Plot Bloch vector
        alpha = current_state[0]
        beta = current_state[1]
        
        r_x = 2 * np.real(alpha * np.conj(beta))
        r_y = 2 * np.imag(alpha * np.conj(beta))
        r_z = np.abs(alpha)**2 - np.abs(beta)**2
        
        # Bloch sphere
        u = np.linspace(0, 2 * np.pi, 100)
        v = np.linspace(0, np.pi, 100)
        x_sphere = np.outer(np.cos(u), np.sin(v))
        y_sphere = np.outer(np.sin(u), np.sin(v))
        z_sphere = np.outer(np.ones(np.size(u)), np.cos(v))
        
        ax1.plot_surface(x_sphere, y_sphere, z_sphere, alpha=0.1, color='blue')
        ax1.scatter([r_x], [r_y], [r_z], color='red', s=100)
        ax1.set_xlim(-1.5, 1.5)
        ax1.set_ylim(-1.5, 1.5)
        ax1.set_zlim(-1.5, 1.5)
        ax1.set_title(f"Bloch Sphere - Step {frame}: {state_labels[frame]}")
        
        # Plot probability amplitudes
        basis_states = ['|0⟩', '|1⟩']
        probabilities = [np.abs(alpha)**2, np.abs(beta)**2]
        phases = [np.angle(alpha), np.angle(beta)]
        
        ax2.bar(basis_states, probabilities, color=['lightblue', 'lightcoral'])
        ax2.set_ylim(0, 1)
        ax2.set_title(f"Measurement Probabilities - Step {frame}")
        ax2.set_ylabel("Probability")
        
        # Add phase information as text
        ax2.text(0, probabilities[0] + 0.05, f"Phase: {phases[0]:.2f} rad", 
                ha='center', va='bottom')
        ax2.text(1, probabilities[1] + 0.05, f"Phase: {phases[1]:.2f} rad", 
                ha='center', va='bottom')
    
    # Create animation
    anim = animation.FuncAnimation(fig, animate, frames=len(states), 
                                 interval=1000, repeat=True)
    
    return anim

def create_circuit_animation(operations: List[List[Any]], 
                           initial_state: str = "0") -> plt.Figure:
    """
    Create an animation showing the circuit being built step by step.
    
    Parameters:
    operations (List[List[Any]]): List of operations to apply
    initial_state (str): Initial state ("0", "1", "+", or "-")
    
    Returns:
    matplotlib.animation.FuncAnimation: The generated animation
    """
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 4))
    fig.patch.set_alpha(0)
    
    # Animation function
    def animate(frame):
        ax.clear()
        
        # Set up the plot area
        ax.set_xlim(-1.5, max(6, len(operations) + 2))
        ax.set_ylim(-1.5, 2.5)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Draw the qubit line
        ax.plot([-1, len(operations) + 1], [0, 0], color='black', linewidth=3)
        
        # Draw initial state
        ax.text(-1, 0, f"|{initial_state}⟩", fontsize=16, ha='center', va='center', 
               weight='bold', bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))
        
        # Draw operations up to current frame
        for i in range(min(frame, len(operations))):
            op = operations[i]
            x_pos = i
            gate_name = op[0]
            param = op[1] if len(op) > 1 else None
            
            # Draw gate box with different colors for different gate types
            gate_color = 'white'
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
                ax.add_patch(plt.Rectangle((x_pos - 0.4, -0.4), 0.8, 0.8,
                                          linewidth=2, edgecolor='black', facecolor=gate_color))
                ax.text(x_pos, 0, gate_name, fontsize=14, ha='center', va='center', 
                       weight='bold')
            elif gate_name == 'Rz':
                ax.add_patch(plt.Rectangle((x_pos - 0.5, -0.4), 1.0, 0.8,
                                          linewidth=2, edgecolor='black', facecolor=gate_color))
                ax.text(x_pos, 0.25, gate_name, fontsize=12, ha='center', va='center', 
                       weight='bold')
                if param is not None:
                    ax.text(x_pos, -0.25, f"{param:.2f}", fontsize=10, ha='center', va='center')
            
            # Draw vertical line from qubit to gate
            ax.plot([x_pos, x_pos], [-0.4, 0.4], color='black', linewidth=1)
        
        # Add measurement symbol at the end if we've completed all operations
        if frame >= len(operations) and len(operations) > 0:
            measure_x = len(operations) + 0.5
            ax.add_patch(plt.Circle((measure_x, 0), 0.3, linewidth=2, 
                                   edgecolor='black', facecolor='white'))
            ax.plot([measure_x-0.2, measure_x+0.2], [0.2, -0.2], color='black', linewidth=2)
            ax.text(measure_x, -0.5, "M", fontsize=14, ha='center', va='center', weight='bold')
        
        ax.set_title(f"Quantum Circuit - Step {frame}")
    
    # Create animation
    anim = animation.FuncAnimation(fig, animate, frames=len(operations) + 1, 
                                 interval=1000, repeat=True)
    
    return anim