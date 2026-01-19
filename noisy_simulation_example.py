import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator, noise

def minimal_noisy_simulation():
    # 1. Create a simple quantum circuit
    # Prepare |+> state: H |0> = |+>
    # Measure in Z basis.
    # Ideal outcome: 50% '0', 50% '1'. Ideal <Z> = 0.
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)

    # 2. Define a noise model
    # Add depolarizing error to the Hadamard gate
    # This will mix the state towards the maximally mixed state I/2
    error_rate = 0.1
    noise_model = noise.NoiseModel()
    
    # Create a 1-qubit depolarizing error
    error = noise.depolarizing_error(error_rate, 1)
    
    # Apply this error to 'h' (Hadamard) gates on all qubits
    noise_model.add_all_qubit_quantum_error(error, ['h'])

    print(f"Noise model: Depolarizing error (p={error_rate}) on H gates.")

    # 3. Simulate with noise
    # AerSimulator with the noise model attached
    backend = AerSimulator(noise_model=noise_model)
    
    # Transpile the circuit for the backend (though simple here, good practice)
    qc_transpiled = transpile(qc, backend)

    # Run the simulation
    shots = 10000
    job = backend.run(qc_transpiled, shots=shots)
    result = job.result()
    counts = result.get_counts()

    print(f"\nSimulation results (shots={shots}):")
    print(f"Counts: {counts}")

    # 4. Calculate Expectation Value of Z measurement
    # Z operator eigenvalues: |0> -> +1, |1> -> -1
    # <Z> = P(0) - P(1) = (Counts('0') - Counts('1')) / Total Shots
    
    count_0 = counts.get('0', 0)
    count_1 = counts.get('1', 0)
    
    expectation_value = (count_0 - count_1) / shots
    
    print(f"Calculated Expectation Value <Z>: {expectation_value:.4f}")
    print("Ideal Expectation Value <Z>: 0.0000")

if __name__ == "__main__":
    minimal_noisy_simulation()
