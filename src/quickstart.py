from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(3)
qc.h(0)
qc.cx(1, 2)
qc.measure_all()

sampler = StatevectorSampler()
result = sampler.run([qc], shots=1024).result()

# 3. Visualizar los resultados
# Uncomment lines 2 and 8 if you are not using Python in a Jupyter notebook
import matplotlib.pyplot as plt
from qiskit.visualization import plot_histogram

counts = result[0].data.meas.get_counts()
plot_histogram(counts)

plt.show()

print(result[0].data.meas.get_counts())