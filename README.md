# graph-state-certification

Simulation the effect of noise in preparing and certifying a cluster state.

## Circuit for preparation

- Preparing all $n$ (odd) qubits in 0 state.
- Apply Hadamard gates to all qubits.
- Apply $\mathrm{C}Z$ gates to qubit pairs (1, 2), (3, 4), ..., (n-2, n-1).
- Apply $\mathrm{C}Z$ gates to qubit pairs (2, 3), (4, 5), ..., (n-1, n).

## Circuit for certifying

### Task 1

- Apply Hadamard gates to all qubits.
- Measuring in computational basis

### Task 2

### Task 3

## Noise model

