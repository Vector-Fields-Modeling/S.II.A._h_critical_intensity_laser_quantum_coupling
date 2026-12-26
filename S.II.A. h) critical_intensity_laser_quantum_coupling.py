import numpy as np 
import matplotlib.pyplot as plt 

# PHYSICAL CONSTANTS (RELATIVISTIC QED REGIME) 
E_Schwinger = 1.32e18 
steps = 1000 
dt = 1e-18 
time = np.linspace(0, steps * dt, steps) * 1e15 # fs 

# ULTRA-INTENSE FIELD REQUIRED TO REACH CHI = 1 DESPITE LOSSES 
E_laser_amplitude = 2.55e15 
gamma = np.zeros(steps) 
chi_e = np.zeros(steps) 
emissions_x, emissions_y = [], [] 
gamma[0] = 5000.0 
np.random.seed(101) 

for t in range(1, steps): 
    E_laser = E_laser_amplitude * np.sin(2 * np.pi * 0.3 * time[t]) 
    chi_e[t] = (abs(E_laser) / E_Schwinger) * gamma[t-1] 
    gamma[t] = gamma[t-1] + 15.0 * np.sin(0.1 * t) 
 
    emission_probability = 0.15 * (1.0 - np.exp(-chi_e[t]**2)) 
    if np.random.random() < emission_probability: 
        photon_energy_fraction = 0.35 * (chi_e[t] / (1.0 + chi_e[t])) 
        gamma[t] -= gamma[t] * photon_energy_fraction 
        emissions_x.append(time[t]) 
        emissions_y.append(gamma[t]) 

# =============================================================================
# PLOT RECONFIGURATION WITH THEORETICAL ANNOTATIONS
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True, dpi=100)  

# --- UPPER PLOT: Lorentz Factor ---
ax1.plot(time, gamma, color='#1f77b4', linewidth=1.8, label='Electron Energy ($\gamma$)') 
ax1.scatter(emissions_x, emissions_y, color='red', marker='*', s=80, zorder=5, label='Photon Emission $\gamma$') 
ax1.set_ylabel('Lorentz Factor ($\gamma$)', fontsize=11)
ax1.tick_params(labelsize=11)
ax1.set_title('Critical Intensity Laser: Quantum Coupling at $\chi_e = 1$', fontsize=12, fontweight='bold') 
ax1.grid(True, linestyle=':', alpha=0.6) 
ax1.legend(loc='upper right', fontsize=10) 

# --- VALUE NOTE: Non-linear emission probability and Quantum Radiation Reaction ---
value_text = (
    "Value Note:\n"
    "At these precise intensity peaks, photon emission probability becomes strictly\n"
    "non-linear, entering the pure 'Quantum Radiation Reaction' regime. The electron\n"
    "no longer behaves as a classical point charge in a vacuum."
)
ax1.text(0.55, 0.50, value_text,  transform=ax1.transAxes, fontsize=10, ha='center', va='center', weight='bold', color='#1e3a5f',
        bbox=dict(facecolor='#f7f9fa', alpha=0.95, edgecolor='#b0bec5', boxstyle='round,pad=0.5'))

# --- LOWER PLOT: Quantum Invariant Parameter Chi_e ---
ax2.plot(time, chi_e, color='purple', linewidth=1.8, label='Quantum Parameter $\chi_e$') 
ax2.axhline(y=1.0, color='red', linestyle='--', linewidth=1.5, label='Critical Threshold ($\chi = 1$)') 

# Visual callouts (Arrows pointing to saturation peaks near 0.05 - 0.15 fs)
ax2.annotate('Volkov Dressed Propagator Regime\n(Saturation Peaks $\chi_e \sim 1.0$)', 
             xy=(0.09, 0.98), xytext=(0.30, 0.74),
             arrowprops=dict(arrowstyle="->", color='black', lw=1.2, connectionstyle="arc3,rad=-0.1"),
             fontsize=9.5, fontweight='bold', color='#111111')
ax2.annotate('', xy=(0.16, 0.98), xytext=(0.29, 0.85),
             arrowprops=dict(arrowstyle="->", color='black', lw=1.2, connectionstyle="arc3,rad=0.1"))

ax2.set_xlabel('Interaction time (fs)', fontsize=11) 
ax2.set_ylabel('Scale of Parameter $\chi_e$', fontsize=11)
ax2.tick_params(labelsize=11)
ax2.set_ylim(-0.05, 1.25) # Extended slightly to provide clean space for labels
ax2.grid(True, linestyle=':', alpha=0.6) 
ax2.legend(loc='upper right', bbox_to_anchor=(1, 0.75), fontsize=10) 

plt.tight_layout() 
plt.show()
