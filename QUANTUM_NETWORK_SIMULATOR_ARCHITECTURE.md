# QuasiKit Quantum Network Simulator Architecture Plan

## Overview

This document outlines the architecture plan for transforming QuasiKit into a quantum network simulator that supports both single quantum computer experiments and quantum network learning using QuISP and NetSquid. The plan includes a redesigned user interface with separate sections for guided learning experiments and free-form circuit building, along with integration of quantum network simulation tools.

## System Architecture

```mermaid
graph TD
    A[User Interface] --> B[Streamlit Frontend]
    B --> C[Lab Runner]
    B --> D[Free-form Circuit Builder]
    C --> E[Study Experiments Module]
    D --> F[Custom Circuit Module]
    E --> G[Quantum Network Simulator]
    F --> H[Local Quantum Simulator]
    G --> I[QuISP Interface]
    G --> J[NetSquid Interface]
    H --> K[Local Backend]
    I --> L[Quantum Hardware Backends]
    J --> L
    C --> M[AI Tutor]
    D --> M
    M --> N[LLM Provider]
    B --> O[Visualization Engine]
    O --> P[Bloch Sphere Visualization]
    O --> Q[Light Analogue Visualization]
    O --> R[Hardware Visualization]
    O --> S[Circuit Visualization]
    O --> T[Network Visualization]
```

## Core Components

### 1. User Interface (Streamlit Frontend)
The main user interface built with Streamlit, providing:
- Main navigation menu to switch between study experiments and free-form lab
- Study Experiments section with guided learning paths
- Free-form Lab section for custom circuit building
- Quantum network visualization and simulation controls
- AI tutor chat interface
- Dark/light mode toggle

### 2. Study Experiments Module
Central component for guided learning:
- Loads and executes predefined lab specifications
- Provides step-by-step guidance through quantum concepts
- Tracks user progress through study experiments
- Integrates with AI tutor for contextual hints
- Visualizes expected outcomes for each experiment

### 3. Custom Circuit Module
Component for free-form quantum circuit building:
- Interactive quantum circuit builder with drag-and-drop interface
- Real-time visualization of quantum states
- Custom gate definition and application
- Export functionality for circuits and results

### 4. Quantum Network Simulator
Advanced simulation engine for quantum networks:
- Integration with QuISP (Quantum Internet Simulator Project) for quantum network protocols
- Integration with NetSquid for discrete-event simulation of quantum networks
- Multi-node quantum network modeling
- Entanglement distribution and quantum communication protocols
- Network topology visualization

### 5. Local Quantum Simulator
Enhanced local quantum simulator with:
- Support for single and multi-qubit operations
- Real-time state tracking and visualization
- Measurement in different bases (X, Y, Z)
- Export functionality for results

### 6. AI Tutor
Enhanced AI agent with:
- Conversational interface for both study experiments and free-form lab
- Context-aware explanations based on current circuit/network state
- Hints and guidance for completing study experiments
- Real-time feedback on circuit building

### 7. Visualization Engine
Comprehensive visualization system:
- Bloch sphere representation for single qubit states
- Light analogue visualization for state components
- Quantum circuit diagrams with export functionality
- Hardware simulator visualization
- 3D quantum processor representation
- Quantum network topology visualization
- Animation of quantum operations and network protocols

## Data Flow

1. User selects either "Study Experiments" or "Free-form Lab" from the main menu
2. For Study Experiments:
   - User selects a predefined experiment from the menu
   - System loads experiment specification and provides step-by-step guidance
   - AI Tutor offers hints and explanations as user progresses
   - User completes experiment and receives feedback
3. For Free-form Lab:
   - User builds custom quantum circuits using the interface
   - System simulates circuit behavior in real-time
   - Visualizations update as the circuit is modified
   - User can run measurements and analyze results
4. For Quantum Network Simulation:
   - User defines network topology and protocols
   - System uses QuISP/NetSquid to simulate network behavior
   - Results are visualized and analyzed
   - AI Tutor provides explanations of network protocols

## Redesigned Features

### Study Experiments with Guided Learning
- Menu-based selection of predefined experiments
- Step-by-step guidance with progress tracking
- Hints and tips from AI tutor
- Expected outcomes visualization
- Completion verification

### Free-form Lab for Custom Experiments
- Blank canvas for building custom quantum circuits
- All visualization tools available
- Real-time state tracking
- Export functionality for circuits and results

### Quantum Network Learning
- Integration with QuISP for quantum internet protocols
- Integration with NetSquid for discrete-event simulation
- Network topology builder and visualizer
- Protocol simulation and analysis
- AI tutor explanations for network concepts

### Simplified User Interface
- Main menu to switch between study and lab modes
- Removal of badges and progress tracking
- Focus on learning through guided experiments
- Clean, intuitive interface for circuit building

## Implementation Roadmap

### Phase 1: Interface Redesign
1. Implement main menu navigation
2. Create Study Experiments section
3. Create Free-form Lab section
4. Remove badges and progress tracking

### Phase 2: Study Experiments Enhancement
1. Implement study experiment selection menu
2. Add step-by-step guidance system
3. Integrate AI tutor hints for experiments
4. Create progress tracking for study experiments

### Phase 3: Quantum Network Integration
1. Integrate QuISP for quantum network simulation
2. Integrate NetSquid for discrete-event simulation
3. Create network topology builder
4. Implement network protocol visualization

### Phase 4: Advanced Features
1. Add collaborative features for shared experiments
2. Implement advanced quantum network protocols
3. Create tutorial system for quantum networks
4. Add performance optimization for large networks

## Future Expansion

The architecture is designed to support future enhancements:
- Additional quantum network protocols and algorithms
- More advanced AI capabilities with multimodal interactions
- Virtual reality interfaces for immersive learning
- Integration with real quantum network hardware
- Advanced quantum error correction visualization
- Quantum cryptography and security protocol simulation