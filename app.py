# app.py
import streamlit as st
import numpy as np
from core.lab_runner import LabRunner
from core.visualization import plot_bloch_sphere, plot_light_analogue, plot_state_probabilities, plot_state_phases
from core.circuit_visualization import create_circuit_diagram
from core.hardware_visualization import create_hardware_layout, create_qubit_connectivity_map
from core.processor_3d_visualization import create_3d_quantum_processor, create_3d_bloch_sphere
from core.animation import create_state_evolution_animation, create_circuit_animation

# Set page config at the very beginning
st.set_page_config(
    page_title="QuasiKit: Interactive Quantum Lab",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Create main menu navigation
st.sidebar.title("🔬 QuasiKit Navigation")
app_mode = st.sidebar.selectbox(
    "Choose the app mode",
    ["Study Experiments", "Free-form Lab"]
)

if app_mode == "Study Experiments":
    st.title("🎓 Study Experiments")
    st.markdown("Select an experiment from the menu to begin your quantum learning journey.")
elif app_mode == "Free-form Lab":
    st.title("🔬 Free-form Lab")
    st.markdown("Build and experiment with your own quantum circuits.")

# --- Initialize Session State ---
if 'lab_runner' not in st.session_state:
    st.session_state.lab_runner = LabRunner()
if 'ops' not in st.session_state:
    st.session_state.ops = []
if 'current_state' not in st.session_state:
    # Start in |0> state
    st.session_state.current_state = np.array([1, 0], dtype=complex)
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False
if 'chat_histories' not in st.session_state:
    st.session_state.chat_histories = {} # Keyed by experiment name or 'free_form_lab'
if 'guidance_text' not in st.session_state:
    st.session_state.guidance_text = ""

# Apply dark mode styling if enabled
if st.session_state.dark_mode:
    st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stSidebar {
        background-color: #1a1c23;
    }
    .stDataFrame {
        background-color: #1a1c23;
        color: #fafafa;
    }
    .stMarkdown {
        color: #fafafa;
    }
    .stMetric {
        background-color: #1a1c23;
        color: #fafafa;
    }
    </style>
    """, unsafe_allow_html=True)

runner = st.session_state.lab_runner

# Add dark/light mode toggle
def toggle_dark_mode():
    st.session_state.dark_mode = not st.session_state.dark_mode

st.sidebar.markdown("---")
if st.sidebar.button("🌓 Toggle Dark Mode"):
    toggle_dark_mode()
    st.rerun()

# --- App Mode Logic ---
if app_mode == "Study Experiments":
    # Study Experiments Mode
    st.sidebar.header("📚 Study Experiments")
    
    # Experiment selection
    experiment_files = {
        "Hadamard Superposition": "labs/hadamard_superposition.yaml",
        "Hadamard Identity": "labs/hadamard_identity.yaml",
        "Rz Rotation": "labs/rz_rotation.yaml",
        "Hello Plus": "labs/hello_plus.yaml"
    }
    
    selected_experiment = st.sidebar.selectbox(
        "Select an experiment",
        list(experiment_files.keys())
    )
    
    # Load experiment specification
    experiment_file = experiment_files[selected_experiment]
    try:
        with open(experiment_file, "r") as f:
            import yaml
            experiment_spec = yaml.safe_load(f)
    except Exception as e:
        st.error(f"Error loading experiment: {str(e)}")
        experiment_spec = None
    
    if experiment_spec:
        # Create two columns for main content and tutor
        col1, col2 = st.columns([60, 40])
        
        with col1:
            # Display experiment description
            st.subheader(f"Experiment: {selected_experiment}")
            st.markdown(f"**Initial State:** `|{experiment_spec.get('state', '0')}⟩`")
            st.markdown(f"**Measurement Basis:** {experiment_spec.get('basis', 'Z')}")
            st.markdown(f"**Shots:** {experiment_spec.get('shots', 1024)}")
            
            # Step-by-step guidance
            st.markdown("---")
            st.subheader("📘 Step-by-Step Guidance")
            
            # Provide guidance based on the experiment
            if selected_experiment == "Hadamard Identity":
                guidance_steps = [
                    "1. We start with the |0⟩ state.",
                    "2. The first H gate transforms |0⟩ into the |+⟩ state.",
                    "3. The second H gate transforms |+⟩ back into the |0⟩ state.",
                    "4. Measuring in the Z basis should yield the '0' outcome with ~100% probability.",
                    "5. Try adding the second H gate by uncommenting line 17 in the YAML file."
                ]
            elif selected_experiment == "Rz Rotation":
                guidance_steps = [
                    "1. We start with the |+⟩ state (on the X-axis of the Bloch sphere).",
                    "2. An Rz gate rotates the qubit state around the Z-axis.",
                    "3. With an angle of π/2, the state should move to the Y-axis.",
                    "4. Measuring in the Y basis should yield the '0' outcome with ~100% probability.",
                    "5. Try changing the rotation angle to see different effects."
                ]
            else:  # Hello Plus
                guidance_steps = [
                    "1. We start with the |+⟩ state.",
                    "2. No operations are applied.",
                    "3. Measuring in the Z basis should yield '0' and '1' with equal probability.",
                    "4. Try adding gates to see how they affect the state."
                ]
            
            for step in guidance_steps:
                st.markdown(step)
            
            # Show experiment visualizations
            st.markdown("---")
            st.subheader("🔬 Experiment Visualizations")
            
            # Get initial state vector for visualizations
            initial_state_map = {
                "0": np.array([1, 0], dtype=complex),
                "1": np.array([0, 1], dtype=complex),
                "+": (1 / np.sqrt(2)) * np.array([1, 1], dtype=complex),
                "-": (1 / np.sqrt(2)) * np.array([1, -1], dtype=complex)
            }
            initial_state_vector = initial_state_map.get(experiment_spec.get('state', '0'), np.array([1, 0], dtype=complex))
            
            # Create tabs for different visualizations
            viz_tab1, viz_tab2, viz_tab3, viz_tab4 = st.tabs(["Circuit", "Bloch Sphere", "Real-time Data", "Light Analogue"])
            
            with viz_tab1:
                st.markdown("#### Circuit Diagram")
                ops = experiment_spec.get('ops', [])
                initial_state = experiment_spec.get('state', '0')
                try:
                    fig_circuit = create_circuit_diagram(ops, initial_state)
                    st.pyplot(fig_circuit)
                except Exception as e:
                    st.warning(f"Could not generate circuit diagram: {str(e)}")
            
            with viz_tab2:
                st.markdown("#### Bloch Sphere")
                try:
                    fig_bloch = plot_bloch_sphere(initial_state_vector)
                    st.pyplot(fig_bloch)
                except Exception as e:
                    st.warning(f"Could not generate Bloch sphere: {str(e)}")
            
            with viz_tab3:
                st.markdown("#### Real-time Data")
                # We'll show the initial state data
                st.markdown("##### State Vector")
                st.code(f"|0⟩: {initial_state_vector[0]:.3f}\n|1⟩: {initial_state_vector[1]:.3f}")
                
                st.markdown("##### Amplitudes")
                amp0 = np.abs(initial_state_vector[0])
                amp1 = np.abs(initial_state_vector[1])
                st.code(f"|0⟩: {amp0:.3f}\n|1⟩: {amp1:.3f}")
                
                st.markdown("##### Phases")
                phase0 = np.angle(initial_state_vector[0])
                phase1 = np.angle(initial_state_vector[1])
                st.code(f"|0⟩: {phase0:.3f} rad\n|1⟩: {phase1:.3f} rad")
            
            with viz_tab4:
                st.markdown("#### Light Analogue")
                try:
                    fig_light = plot_light_analogue(initial_state_vector)
                    st.pyplot(fig_light)
                except Exception as e:
                    st.warning(f"Could not generate light analogue: {str(e)}")
            
            # Run the experiment
            st.markdown("---")
            st.subheader("🔬 Run Experiment")
            if st.button("Run Experiment"):
                try:
                    results, _ = runner.run(experiment_spec)
                    st.write("Counts:", results)
                    
                    # Visualize results
                    st.bar_chart(results)
                except Exception as e:
                    st.error(f"Error running experiment: {str(e)}")
        
        with col2:
            # AI Tutor Chat for this experiment (expandable)
            with st.expander("🤖 AI Tutor Chat", expanded=True):
                st.markdown("Ask questions about this experiment:")

                # Get the chat history for the current experiment
                if selected_experiment not in st.session_state.chat_histories:
                    st.session_state.chat_histories[selected_experiment] = []
                current_chat_history = st.session_state.chat_histories[selected_experiment]

                if st.button("Clear Chat History", key=f"clear_chat_{selected_experiment}"):
                    st.session_state.chat_histories[selected_experiment] = []
                    st.rerun()
                
                # Display chat history
                for message in current_chat_history:
                    with st.chat_message(message["role"]):
                        st.markdown(message["content"])
                
                # Chat input
                if prompt := st.chat_input("Ask about this experiment..."):
                    # Add user message to chat history
                    current_chat_history.append({"role": "user", "content": prompt})
                    # Display user message
                    with st.chat_message("user"):
                        st.markdown(prompt)
                    
                    # Generate context for the tutor
                    context = {
                        "experiment": selected_experiment,
                        "spec": experiment_spec,
                        "current_state": initial_state_vector.tolist() if 'initial_state_vector' in locals() else None
                    }
                    
                    # Get tutor response
                    with st.chat_message("assistant"):
                        with st.spinner("Thinking..."):
                            response = runner.tutor.chat(prompt, context)
                            st.markdown(response)
                    
                    # Add assistant response to chat history
                    current_chat_history.append({"role": "assistant", "content": response})
                    # Rerun to update the display
                    st.rerun()

elif app_mode == "Free-form Lab":
    # Free-form Lab Mode (existing functionality)
    # --- Sidebar for Controls ---
    with st.sidebar:
        st.header("🛠️ Experiment Controls")

        # Initial State Selection
        initial_state_name = st.selectbox(
            "1. Select Initial State",
            ("0", "1", "+", "-"),
            key="initial_state_selector"
        )

        if st.button("Reset Circuit", help="Clear all gates and reset to the initial state."):
            runner.backend.generate(initial_state_name)
            st.session_state.current_state = runner.backend.state.copy()
            st.session_state.ops = []
            st.session_state.guidance_text = "" # Clear guidance
            st.rerun()

        st.markdown("---")

        # Add Operation
        st.subheader("2. Add Quantum Gates")
        gate_options = ["H", "X", "Y", "Z", "S", "T", "Rz"]
        selected_gate = st.selectbox("Select Gate", gate_options)

        param = None
        if selected_gate == "Rz":
            param = st.number_input("Rotation Angle (radians)", value=np.pi/2, format="%.4f")

        if st.button("Add Gate to Circuit"):
            op = [selected_gate]
            if param is not None:
                op.append(param)
            st.session_state.ops.append(op)
            # Apply the gate immediately for live visualization
            runner.backend.manipulate([op])
            st.session_state.current_state = runner.backend.state.copy()
            st.rerun()

        st.markdown("---")

        # Measurement
        st.subheader("3. Perform Measurement")
        basis = st.selectbox("Measurement Basis", ("Z", "X", "Y"))
        shots = st.slider("Number of Shots", 1, 2048, 1024)
        
        st.markdown("---")
        st.subheader("🤖 Quantum Tutor Chat")

        # Get the chat history for the free-form lab
        lab_chat_key = "free_form_lab"
        if lab_chat_key not in st.session_state.chat_histories:
            st.session_state.chat_histories[lab_chat_key] = []
        current_chat_history = st.session_state.chat_histories[lab_chat_key]

        if st.button("Clear Chat History", key="clear_chat_lab"):
            st.session_state.chat_histories[lab_chat_key] = []
            st.rerun()

        # Display chat history
        for message in current_chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask about quantum computing..."):
            current_chat_history.append({"role": "user", "content": prompt})
            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Generate context for the tutor
            context = {
                "initial_state": initial_state_name,
                "operations": st.session_state.ops,
                "current_state": st.session_state.current_state.tolist(),
                "measurement_basis": basis,
                "shots": shots
            }
            
            # Get tutor response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = runner.tutor.chat(prompt, context)
                    st.markdown(response)
            
            current_chat_history.append({"role": "assistant", "content": response})
            # Rerun to update the display
            st.rerun()

    # --- Main Panel for Display ---
    col1, col2, col3, col4 = st.columns([1, 1.5, 1.5, 1.5])

    with col1:
        st.header("📜 Circuit")
        st.write(f"**Initial State:** `|{initial_state_name}>`")
        if not st.session_state.ops:
            st.info("Add gates from the sidebar to build your circuit.")
        else:
            # We will check if any remove button was clicked after drawing them all
            gate_to_remove_index = None
            for i, op in enumerate(st.session_state.ops):
                op_col, remove_col = st.columns([4, 1])
                op_str = f"{i+1}. {op[0]}" + (f"({op[1]:.3f})" if len(op) > 1 else "")
                op_col.code(op_str, language="text")
                if remove_col.button("❌", key=f"remove_op_{i}", help="Remove this gate"):
                    gate_to_remove_index = i

            # If a remove button was clicked, modify the state and rerun
            if gate_to_remove_index is not None:
                st.session_state.ops.pop(gate_to_remove_index)

                # Recalculate the state from the beginning to ensure correctness
                runner.backend.generate(initial_state_name)
                if st.session_state.ops: # Only manipulate if there are ops left
                    runner.backend.manipulate(st.session_state.ops)
                
                st.session_state.current_state = runner.backend.state.copy()
                st.rerun()
            
            # Add circuit diagram visualization
            st.markdown("---")
            st.subheader("Circuit Diagram")
            try:
                fig_circuit = create_circuit_diagram(st.session_state.ops, initial_state_name)
                st.pyplot(fig_circuit)
                
                # Add export buttons
                st.markdown("---")
                st.subheader("Export Circuit Diagram")
                col_export1, col_export2 = st.columns(2)
                
                with col_export1:
                    if st.button("💾 Export as PNG"):
                        # In a real implementation, we would use st.download_button
                        # For now, we'll just show a message
                        st.info("PNG export would be available here")
                
                with col_export2:
                    if st.button("💾 Export as SVG"):
                        # In a real implementation, we would use st.download_button
                        # For now, we'll just show a message
                        st.info("SVG export would be available here")
            except Exception as e:
                st.warning(f"Could not generate circuit diagram: {str(e)}")

    with col2:
        st.header("🌐 Bloch Sphere")
        fig_bloch = plot_bloch_sphere(st.session_state.current_state)
        st.pyplot(fig_bloch)
        
        st.markdown("---")
        st.subheader("📊 Probabilities")
        try:
            fig_probs = plot_state_probabilities(st.session_state.current_state)
            st.pyplot(fig_probs)
        except Exception as e:
            st.warning(f"Could not generate probability plot: {str(e)}")

    with col3:
        st.header("💡 Quantum Light Analogue")
        fig_light = plot_light_analogue(st.session_state.current_state)
        st.pyplot(fig_light)
        
        st.markdown("---")
        st.subheader("🔍 Phase Angles")
        try:
            fig_phases = plot_state_phases(st.session_state.current_state)
            st.pyplot(fig_phases)
        except Exception as e:
            st.warning(f"Could not generate phase plot: {str(e)}")

    with col4:
        st.header("📈 Real-time Data")
        st.markdown("#### State Vector")
        st.code(f"|0⟩: {st.session_state.current_state[0]:.3f}\n|1⟩: {st.session_state.current_state[1]:.3f}")
        
        st.markdown("#### Amplitudes")
        amp0 = np.abs(st.session_state.current_state[0])
        amp1 = np.abs(st.session_state.current_state[1])
        st.code(f"|0⟩: {amp0:.3f}\n|1⟩: {amp1:.3f}")
        
        st.markdown("#### Phases")
        phase0 = np.angle(st.session_state.current_state[0])
        phase1 = np.angle(st.session_state.current_state[1])
        st.code(f"|0⟩: {phase0:.3f} rad\n|1⟩: {phase1:.3f} rad")

    # --- Guidance Section ---
    st.markdown("---")
    st.header("📘 Step-by-Step Guidance")
    if st.button("Get Guidance for Current Circuit"):
        try:
            with st.spinner("Generating guidance..."):
                guidance = runner.tutor.provide_guidance(st.session_state.ops, initial_state_name)
                st.session_state.guidance_text = guidance
        except Exception as e:
            st.session_state.guidance_text = f"Could not generate guidance: {str(e)}"
    
    if st.session_state.guidance_text:
        st.markdown(st.session_state.guidance_text)

    # --- Hardware Visualization Section ---
    st.markdown("---")
    st.header("🖥️ Quantum Hardware Simulator")

    # Create tabs for different hardware visualizations
    hw_tab1, hw_tab2 = st.tabs(["2D Layout", "3D Processor"])

    with hw_tab1:
        # Create two columns for 2D hardware visualizations
        hw_col1, hw_col2 = st.columns(2)

        with hw_col1:
            st.subheader("Processor Layout")
            try:
                fig_hardware = create_hardware_layout()
                st.pyplot(fig_hardware)
            except Exception as e:
                st.warning(f"Could not generate hardware layout: {str(e)}")

        with hw_col2:
            st.subheader("Qubit Connectivity")
            try:
                # For now, we'll use a default qubit (0) as the current qubit
                # In a more advanced implementation, this would track the actual current qubit
                fig_connectivity = create_qubit_connectivity_map(st.session_state.ops, 0)
                st.pyplot(fig_connectivity)
            except Exception as e:
                st.warning(f"Could not generate connectivity map: {str(e)}")

    with hw_tab2:
        st.subheader("3D Quantum Processor")
        try:
            fig_3d_processor = create_3d_quantum_processor(
                qubit_count=5,
                operations=st.session_state.ops,
                state_vector=st.session_state.current_state
            )
            st.plotly_chart(fig_3d_processor, use_container_width=True)
        except Exception as e:
            st.warning(f"Could not generate 3D processor visualization: {str(e)}")
        
        st.subheader("3D Bloch Sphere")
        try:
            fig_3d_bloch = create_3d_bloch_sphere(st.session_state.current_state)
            st.plotly_chart(fig_3d_bloch, use_container_width=True)
        except Exception as e:
            st.warning(f"Could not generate 3D Bloch sphere: {str(e)}")

    # --- Animation Section ---
    st.markdown("---")
    st.header("🎬 Quantum State Evolution")

    # Create tabs for different animations
    anim_tab1, anim_tab2 = st.tabs(["State Evolution", "Circuit Building"])

    with anim_tab1:
        st.subheader("Bloch Sphere Evolution")
        st.info("Animation would be displayed here in a full implementation")
        # In a full implementation, we would use:
        # try:
        #     anim_state = create_state_evolution_animation(st.session_state.ops, initial_state_name)
        #     st.pyplot(anim_state)
        # except Exception as e:
        #     st.warning(f"Could not generate state evolution animation: {str(e)}")

    with anim_tab2:
        st.subheader("Circuit Building Animation")
        st.info("Animation would be displayed here in a full implementation")
        # In a full implementation, we would use:
        # try:
        #     anim_circuit = create_circuit_animation(st.session_state.ops, initial_state_name)
        #     st.pyplot(anim_circuit)
        # except Exception as e:
        #     st.warning(f"Could not generate circuit animation: {str(e)}")

    # --- Results Section ---
    st.markdown("---")
    st.header("📊 Measurement Results")

    if st.button("Run Measurement"):
        # Construct the full experiment spec from the UI state
        spec = {
            'state': initial_state_name,
            'ops': st.session_state.ops,
            'basis': basis,
            'shots': shots
        }
        results, _ = runner.run(spec)

        st.write("Counts:")
        st.bar_chart(results)
        st.write("Tutor's Explanation:")
        with st.expander("See explanation"):
            explanation = runner.explain(results, spec)
            st.markdown(explanation)
