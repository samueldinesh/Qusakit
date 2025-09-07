# QuasiKit: Quantum Network Simulator

An educational, interactive quantum network simulator that demonstrates **Generate → Manipulate → Read** for quantum states with advanced visualization, AI tutoring, and quantum network simulation capabilities using QuISP and NetSquid. Includes:

## Current Features
- Interactive circuit builder with real-time visualization
- Support for quantum gates (H, X, Y, Z, S, T, Rz)
- Measurement in **Z / X / Y** bases
- **Bloch sphere** visualization
- **Light analogue** visualization of quantum states
- Exportable experiment specifications (YAML)
- AI-powered "Tutor" explanations using Google Gemini API
- Interactive learning through hands-on experimentation
- Study experiments with guided learning
- Free-form lab for custom circuit building

## Enhanced Features (Planned)
- Quantum network simulation with QuISP and NetSquid integration
- 3D quantum processor visualization with hardware representation
- Animated quantum operations showing state evolution
- Conversational AI tutor with step-by-step guidance
- Real-time feedback as users build circuits
- Network topology builder and visualizer
- Quantum network protocol simulation
- Interactive tutorials and learning paths
- Collaborative features for shared experiments

## Architecture Overview

QuasiKit is built with a modular architecture that supports both single quantum computer experiments and quantum network simulation:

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
```

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Development Roadmap

For detailed implementation plans, see:
- [Quantum Network Architecture Plan](QUANTUM_NETWORK_SIMULATOR_ARCHITECTURE.md)
- [Quantum Network Implementation Roadmap](QUANTUM_NETWORK_IMPLEMENTATION_ROADMAP.md)

## Contributing

We welcome contributions! Please see our development guide for details on how to contribute to QuasiKit.

## License

MIT License - see LICENSE file for details.