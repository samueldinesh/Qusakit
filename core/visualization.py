# core/visualization.py
import numpy as np
import matplotlib.pyplot as plt
import qutip

def plot_bloch_sphere(state_vector: np.ndarray):
    """
    Generates a Matplotlib figure of the Bloch sphere for a given state vector.
    """
    fig = plt.figure()
    b = qutip.Bloch(fig=fig)
    
    # qutip expects a Qobj, so we convert our numpy array
    q_obj = qutip.Qobj(state_vector)
    b.add_states(q_obj)
    
    b.make_sphere()
    return fig

def plot_light_analogue(state_vector: np.ndarray):
    """
    Generates a "light analogue" visualization of a qubit state.
    This is a polar plot showing the amplitude and phase of the |0> and |1> components.
    """
    c0, c1 = state_vector[0], state_vector[1]
    
    amp0, amp1 = np.abs(c0), np.abs(c1)
    phase0, phase1 = np.angle(c0), np.angle(c1)
    
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})
    fig.patch.set_alpha(0) # Make figure background transparent
    ax.patch.set_alpha(0) # Make axes background transparent

    ax.plot([0, phase0], [0, amp0], color='deepskyblue', linewidth=3, marker='o', label=f'|0⟩: Amp={amp0:.2f}, Phase={np.degrees(phase0):.1f}°')
    ax.plot([0, phase1], [0, amp1], color='orangered', linewidth=3, marker='o', label=f'|1⟩: Amp={amp1:.2f}, Phase={np.degrees(phase1):.1f}°')
    
    ax.set_ylim(0, 1)
    ax.set_yticklabels([]) # Hide radial labels
    ax.set_thetagrids([0, 90, 180, 270], ['0°', '90°', '180°', '270°'])
    ax.set_title("State Vector Components\n(Length = Amplitude, Angle = Phase)", va='bottom')
    
    ax.legend(loc='upper left', bbox_to_anchor=(1.05, 1))
    plt.tight_layout()
    return fig

def plot_state_probabilities(state_vector: np.ndarray):
    """
    Plot the measurement probabilities of a quantum state.
    
    Parameters:
    state_vector (np.ndarray): Quantum state vector [α, β]
    
    Returns:
    matplotlib.figure.Figure: The generated probability plot
    """
    # Calculate probabilities
    prob_0 = np.abs(state_vector[0])**2
    prob_1 = np.abs(state_vector[1])**2
    
    # Create bar chart
    fig, ax = plt.subplots(figsize=(6, 4))
    fig.patch.set_alpha(0)  # Make figure background transparent
    
    bars = ax.bar(['|0⟩', '|1⟩'], [prob_0, prob_1],
                  color=['lightblue', 'lightcoral'])
    
    # Add value labels on bars
    ax.bar_label(bars, [f'{prob_0:.3f}', f'{prob_1:.3f}'], padding=3)
    
    ax.set_ylim(0, 1)
    ax.set_ylabel('Probability')
    ax.set_title('Measurement Probabilities')
    
    # Add grid for better readability
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    return fig

def plot_state_phases(state_vector: np.ndarray):
    """
    Plot the phase angles of a quantum state.
    
    Parameters:
    state_vector (np.ndarray): Quantum state vector [α, β]
    
    Returns:
    matplotlib.figure.Figure: The generated phase plot
    """
    # Calculate phases
    phase_0 = np.angle(state_vector[0])
    phase_1 = np.angle(state_vector[1])
    
    # Create bar chart
    fig, ax = plt.subplots(figsize=(6, 4))
    fig.patch.set_alpha(0)  # Make figure background transparent
    
    bars = ax.bar(['|0⟩ Phase', '|1⟩ Phase'], [phase_0, phase_1],
                  color=['lightblue', 'lightcoral'])
    
    # Add value labels on bars
    ax.bar_label(bars, [f'{phase_0:.3f} rad', f'{phase_1:.3f} rad'], padding=3)
    
    ax.set_ylabel('Phase (radians)')
    ax.set_title('State Phase Angles')
    
    # Add grid for better readability
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    return fig