from qiskit_ibm_runtime import QiskitRuntimeService

QiskitRuntimeService.save_account(
    # For `token`, use the 44-character API_KEY you created
    # and saved from the IBM Quantum Platform Home dashboard
    token="",
    instance="", # Optional
    overwrite=True
)