from qiskit import QuantumCircuit
from qiskit_aer import Aer
import string


def generate_password(length: int = 16, charset=None) -> str:
    if charset is None:
        charset = string.ascii_letters + string.digits + string.punctuation

    num_chars = len(charset)
    backend = Aer.get_backend('aer_simulator')  # Updated backend
    password = ""

    for _ in range(length):
        num_qubits = (num_chars - 1).bit_length()

        # Build quantum circuit
        qc = QuantumCircuit(num_qubits, num_qubits)
        qc.h(range(num_qubits))
        qc.measure(range(num_qubits), range(num_qubits))

        # Run circuit on simulator
        qc_compiled = qc.compile(backend)  # compile for simulator
        result = backend.run(qc_compiled, shots=1).result()

        # Extract random bitstring
        bitstring = list(result.get_counts().keys())[0]
        rand_int = int(bitstring, 2)

        # Map to charset
        idx = rand_int % num_chars
        password += charset[idx]

    return password
