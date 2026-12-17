[github_project_readme.md](https://github.com/user-attachments/files/36500738/github_project_readme.md)
# Cell Osmosis and Volume Change Simulation

**Course:** INF112 – Programming II (2026–2027 Fall)  
**Department:** Bioengineering Department, Gebze Technical University  
**Group:** Group 10  

---

## 1. Project Overview

This project presents a modular Python simulation modeling passive water movement (osmosis) across a semipermeable cell membrane in **hypotonic**, **isotonic**, and **hypertonic** environments. Using only course-approved libraries (`numpy` and `matplotlib`), the simulation calculates time-dependent cell volume trajectories, exports reproducible numerical outputs, and generates publication-ready visualizations comparing cellular swelling, stability, and shrinkage.

### Core Objectives
* Formulate a physically bounded, simplified mathematical model of osmotic water flux and volume relaxation.
* Simulate cell volume dynamics over $t \in [0, 60]\ \text{s}$ across three extracellular osmolarities ($150$, $300$, and $450\ \text{mOsm/L}$).
* Quantify absolute ($\Delta V$) and percentage ($\%\Delta V$) volume changes and identify the condition causing the largest response.
* Visualize temporal volume curves and initial-versus-final volume comparisons.

---

## 2. Repository Structure

```text
.
├── osmosis_simulation.py        # Main Python script (5-module simulation pipeline)
├── simulation_results.csv       # Generated time-series numerical dataset (200 time points)
├── fig1_volume_over_time.png    # Line plot: Cell Volume vs. Time across 3 environments
├── fig2_initial_vs_final.png    # Grouped bar chart: Initial vs. Final Cell Volume
├── requirements.txt             # Required Python packages (numpy, matplotlib)
└── README.md                    # Project documentation
```

---

## 3. Data Source and Simulation Parameters

Rather than using an external experimental dataset, this project generates synthetic physiological time-series data based on standard mammalian cell parameters ($C_{\text{in}} \approx 300\ \text{mOsm/L}$, $V_0 = 100.0\ \mu\text{m}^3$).

| Parameter | Symbol | Value | Description |
| :--- | :---: | :---: | :--- |
| Initial cell volume | $V_0$ | $100.0\ \mu\text{m}^3$ | Baseline cell volume at $t = 0\ \text{s}$ |
| Internal solute concentration | $C_{\text{in}}$ | $300.0\ \text{mOsm/L}$ | Physiological intracellular osmolarity |
| Hypotonic concentration | $C_{\text{out, hypo}}$ | $150.0\ \text{mOsm/L}$ | Water moves **into the cell** |
| Isotonic concentration | $C_{\text{out, iso}}$ | $300.0\ \text{mOsm/L}$ | **No net movement** |
| Hypertonic concentration | $C_{\text{out, hyper}}$ | $450.0\ \text{mOsm/L}$ | Water moves **out of the cell** |
| Membrane rate constant | $k$ | $0.08\ \text{s}^{-1}$ | Effective relaxation rate ($\tau = 1/k = 12.5\ \text{s}$) |
| Time domain | $t$ | $0\text{–}60\ \text{s}$ | $200$ evenly spaced points via `numpy.linspace` |

---

## 4. Mathematical Model and Algorithm

The simulation models an idealized single cell in an infinite extracellular bath where intracellular solute ($n_{\text{solute}}$) is conserved:

$$n_{\text{solute}} = C_{\text{in}} \cdot V_0 = \text{constant}$$

At osmotic equilibrium ($C_{\text{in, eq}} = C_{\text{out}}$), the ideal Boyle–van 't Hoff equilibrium volume is:

$$V_{\text{eq}} = V_0 \frac{C_{\text{in}}}{C_{\text{out}}}$$

Water flux toward equilibrium is modeled as a first-order relaxation process:

$$\frac{dV}{dt} = k\,(V_{\text{eq}} - V)$$

Solving analytically with the initial condition $V(0) = V_0$ yields the trajectory evaluated in the code:

$$V(t) = V_{\text{eq}} + (V_0 - V_{\text{eq}})\,e^{-kt}$$

Percentage volume change at $t_{\text{final}} = 60\ \text{s}$ is calculated as:

$$\%\Delta V = \frac{V_{\text{final}} - V_0}{V_0} \times 100$$

### Five-Module Pipeline (`osmosis_simulation.py`)
1. **Module 1 – Simulation Setup and Data Generation (`setup_simulation`):** Initializes parameters, environments, and the time array $t$.
2. **Module 2 – Osmotic Volume Change Modeling (`water_direction`, `volume_model`):** Determines net water flow direction and computes $V(t)$ using vectorized NumPy operations.
3. **Module 3 – Cell Volume Simulation (`run_simulation`, `save_simulation_data`):** Runs the model for all three environments and exports results to `simulation_results.csv`.
4. **Module 4 – Data Analysis and Comparison (`analyze_results`):** Computes $\Delta V$ and $\%\Delta V$, identifies the greatest change, and prints a formatted summary table.
5. **Module 5 – Visualization Dashboard (`plot_results`):** Generates and saves `fig1_volume_over_time.png` and `fig2_initial_vs_final.png` at 300 DPI.

---

## 5. Dependencies and How to Run

### Required Python Packages
Only libraries covered in the course curriculum are required (listed in `requirements.txt`):
* `numpy`
* `matplotlib`

### Installation and Execution
1. Clone or download this repository:
   ```bash
   git clone <YOUR_REPOSITORY_URL>
   cd <YOUR_REPOSITORY_FOLDER>
   ```
2. Install the required packages (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```
3. Run the simulation script:
   ```bash
   python osmosis_simulation.py
   ```

Running the script prints the summary table to the console and automatically saves `simulation_results.csv`, `fig1_volume_over_time.png`, and `fig2_initial_vs_final.png` in the working directory.

---

## 6. Summary of Results

| Environment | $C_{\text{out}}$ ($\text{mOsm/L}$) | Water Movement | $V_{\text{initial}}$ ($\mu\text{m}^3$) | $V_{\text{final}}$ at $60\ \text{s}$ ($\mu\text{m}^3$) | Change ($\%$) |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **Hypotonic** | $150.0$ | Into the cell | $100.00$ | $199.18$ | $+99.18\%$ |
| **Isotonic** | $300.0$ | No net movement | $100.00$ | $100.00$ | $0.00\%$ |
| **Hypertonic** | $450.0$ | Out of the cell | $100.00$ | $66.94$ | $-33.06\%$ |

### Visualizations

![Cell Volume vs. Time](fig1_volume_over_time.png)

![Initial vs. Final Cell Volume](fig2_initial_vs_final.png)

---

## 7. Group 10 Contributors

* **Ezgi Saçi** – `230109009042`
* **Zehra Özdemir** – `230109009049`
* **Elif Sena Polat** – `240109009024`
* **Ayşe Özdemir** – `240109009042`
