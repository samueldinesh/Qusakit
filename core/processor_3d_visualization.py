# core/processor_3d_visualization.py
import plotly.graph_objects as go
import numpy as np
from typing import List, Tuple

def create_3d_quantum_processor(qubit_count: int = 5, 
                              operations: List[List] = None,
                              state_vector: np.ndarray = None) -> go.Figure:
    """
    Create a 3D visualization of a quantum processor with qubits and operations.
    
    Parameters:
    qubit_count (int): Number of qubits to display
    operations (List[List]): List of operations applied to qubits
    state_vector (np.ndarray): Current quantum state vector
    
    Returns:
    plotly.graph_objects.Figure: The generated 3D processor visualization
    """
    # Create figure
    fig = go.Figure()
    
    # Define qubit positions in 3D space (arranged in a circle)
    theta = np.linspace(0, 2*np.pi, qubit_count, endpoint=False)
    x_qubits = np.cos(theta)
    y_qubits = np.sin(theta)
    z_qubits = np.zeros(qubit_count)
    
    # Add qubits as spheres
    fig.add_trace(go.Scatter3d(
        x=x_qubits,
        y=y_qubits,
        z=z_qubits,
        mode='markers',
        marker=dict(
            size=12,
            color='lightblue',
            symbol='circle',
            line=dict(color='darkblue', width=2)
        ),
        name='Qubits',
        text=[f'Qubit {i}' for i in range(qubit_count)],
        hoverinfo='text'
    ))
    
    # Add qubit labels
    for i in range(qubit_count):
        fig.add_trace(go.Scatter3d(
            x=[x_qubits[i]],
            y=[y_qubits[i]],
            z=[z_qubits[i] + 0.2],
            mode='text',
            text=[str(i)],
            textfont=dict(size=14, color='black'),
            showlegend=False
        ))
    
    # Add connections between qubits (forming a ring)
    for i in range(qubit_count):
        next_i = (i + 1) % qubit_count
        fig.add_trace(go.Scatter3d(
            x=[x_qubits[i], x_qubits[next_i]],
            y=[y_qubits[i], y_qubits[next_i]],
            z=[z_qubits[i], z_qubits[next_i]],
            mode='lines',
            line=dict(color='lightgray', width=3),
            showlegend=False
        ))
    
    # Add state visualization if provided
    if state_vector is not None and len(state_vector) == 2:
        # Visualize the state as a vector from the first qubit
        # Real part on x-axis, imaginary part on y-axis
        real_part = state_vector[0].real
        imag_part = state_vector[0].imag
        
        fig.add_trace(go.Scatter3d(
            x=[0, real_part * 0.5],
            y=[0, imag_part * 0.5],
            z=[0.5, 0.5],
            mode='lines+markers',
            line=dict(color='red', width=5),
            marker=dict(size=8, color='red'),
            name='State Vector',
            showlegend=True
        ))
    
    # Add operations if provided
    if operations:
        # Position operations above the qubit ring
        op_z = 0.3
        for i, op in enumerate(operations[:5]):  # Limit to first 5 operations for clarity
            op_x = x_qubits[i % qubit_count] * 0.7
            op_y = y_qubits[i % qubit_count] * 0.7
            
            fig.add_trace(go.Scatter3d(
                x=[op_x],
                y=[op_y],
                z=[op_z],
                mode='markers+text',
                marker=dict(size=10, color='orange', symbol='diamond'),
                text=[op[0]],
                textposition="top center",
                name=f'Operation {i+1}',
                showlegend=True
            ))
    
    # Update layout
    fig.update_layout(
        title="3D Quantum Processor Visualization",
        scene=dict(
            xaxis=dict(title='X'),
            yaxis=dict(title='Y'),
            zaxis=dict(title='Z'),
            aspectmode='cube'
        ),
        width=800,
        height=600,
        showlegend=True
    )
    
    return fig

def create_3d_bloch_sphere(state_vector: np.ndarray) -> go.Figure:
    """
    Create a 3D Bloch sphere visualization of a quantum state.
    
    Parameters:
    state_vector (np.ndarray): Quantum state vector [α, β]
    
    Returns:
    plotly.graph_objects.Figure: The generated 3D Bloch sphere
    """
    # Create figure
    fig = go.Figure()
    
    # Create sphere
    u = np.linspace(0, 2 * np.pi, 20)
    v = np.linspace(0, np.pi, 20)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(np.size(u)), np.cos(v))
    
    # Add sphere surface
    fig.add_trace(go.Surface(
        x=x_sphere, y=y_sphere, z=z_sphere,
        opacity=0.3,
        showscale=False,
        colorscale='Blues',
        name='Bloch Sphere'
    ))
    
    # Calculate Bloch vector components
    # For a state |ψ⟩ = α|0⟩ + β|1⟩, the Bloch vector is:
    # r_x = 2*Re(α*conj(β))
    # r_y = 2*Im(α*conj(β))
    # r_z = |α|² - |β|²
    
    alpha = state_vector[0]
    beta = state_vector[1]
    
    r_x = 2 * np.real(alpha * np.conj(beta))
    r_y = 2 * np.imag(alpha * np.conj(beta))
    r_z = np.abs(alpha)**2 - np.abs(beta)**2
    
    # Add Bloch vector
    fig.add_trace(go.Scatter3d(
        x=[0, r_x],
        y=[0, r_y],
        z=[0, r_z],
        mode='lines+markers',
        line=dict(color='red', width=8),
        marker=dict(size=6, color='red'),
        name='Bloch Vector',
        showlegend=True
    ))
    
    # Add state point
    fig.add_trace(go.Scatter3d(
        x=[r_x],
        y=[r_y],
        z=[r_z],
        mode='markers',
        marker=dict(size=10, color='red'),
        name='State Point',
        showlegend=True
    ))
    
    # Add axes
    axis_length = 1.2
    fig.add_trace(go.Scatter3d(
        x=[-axis_length, axis_length],
        y=[0, 0],
        z=[0, 0],
        mode='lines',
        line=dict(color='black', width=3),
        showlegend=False
    ))
    
    fig.add_trace(go.Scatter3d(
        x=[0, 0],
        y=[-axis_length, axis_length],
        z=[0, 0],
        mode='lines',
        line=dict(color='black', width=3),
        showlegend=False
    ))
    
    fig.add_trace(go.Scatter3d(
        x=[0, 0],
        y=[0, 0],
        z=[-axis_length, axis_length],
        mode='lines',
        line=dict(color='black', width=3),
        showlegend=False
    ))
    
    # Add axis labels
    fig.add_trace(go.Scatter3d(
        x=[axis_length, 0, 0],
        y=[0, axis_length, 0],
        z=[0, 0, axis_length],
        mode='text',
        text=['X', 'Y', 'Z'],
        textfont=dict(size=14, color='black'),
        showlegend=False
    ))
    
    # Update layout
    fig.update_layout(
        title="3D Bloch Sphere Representation",
        scene=dict(
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
            aspectmode='cube'
        ),
        width=600,
        height=600,
        showlegend=True
    )
    
    return fig