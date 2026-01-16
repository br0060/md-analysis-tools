"""
RMSD analysis example for molecular dynamics trajectories.

This script demonstrates how RMSD can be calculated and plotted
using MDAnalysis. Data paths are placeholders and should be replaced
with user-provided trajectories.
"""

import MDAnalysis as mda
from MDAnalysis.analysis import rms
import matplotlib.pyplot as plt

# ---- Load system (example placeholders) ----
topology = "data/structure.pdb"      # example structure file
trajectory = "data/trajectory.xtc"   # example trajectory file

# Create Universe
u = mda.Universe(topology, trajectory)

# Select protein backbone
protein = u.select_atoms("protein and backbone")

# RMSD calculation
rmsd = rms.RMSD(protein, protein).run()

# Extract RMSD values
time = rmsd.rmsd[:, 1]   # time (ps)
values = rmsd.rmsd[:, 2] # RMSD (Å)

# Plot RMSD
plt.figure(figsize=(6,4))
plt.plot(time, values, label="Backbone RMSD")
plt.xlabel("Time (ps)")
plt.ylabel("RMSD (Å)")
plt.title("RMSD Analysis Example")
plt.legend()
plt.tight_layout()
plt.show()
