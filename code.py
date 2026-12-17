"""
Cell Osmosis and Volume Change Simulation
INF112 - MBG624 Term Project

Model (simplified, one cell in an infinite bath):
    V_eq  = V0 * C_in / C_out              equilibrium volume (solute amount is conserved)
    dV/dt = k * (V_eq - V)                 water flows toward equilibrium
    V(t)  = V_eq + (V0 - V_eq)*exp(-k*t)   exact solution

Libraries used: numpy, matplotlib only.
"""

import numpy as np
import matplotlib.pyplot as plt


# =====================================================================
# MODULE 1: Simulation Setup and Data Generation
# =====================================================================
def setup_simulation():
    """Define biological parameters, environments and time points."""
    params = {
        "V0": 100.0,      # initial cell volume (um^3)
        "C_in": 300.0,    # internal solute concentration (mOsm/L)
        "k": 0.08,        # membrane rate constant (1/s); time constant = 1/k = 12.5 s
    }

    # External environments: name -> external concentration (mOsm/L)
    environments = {
        "Hypotonic": 150.0,
        "Isotonic": 300.0,
        "Hypertonic": 450.0,
    }

    # 200 evenly spaced time points from 0 to 60 seconds
    t = np.linspace(0, 60, 200)
    return params, environments, t


# =====================================================================
# MODULE 2: Osmotic Volume Change Modeling
# =====================================================================
def water_direction(C_in, C_out):
    """Return the direction of net water movement from the concentration difference."""
    if np.isclose(C_in, C_out):
        return "No net movement"
    elif C_out < C_in:          # more solute inside -> water follows solute in
        return "Into the cell"
    else:                       # more solute outside -> water leaves the cell
        return "Out of the cell"


def volume_model(t, V0, C_in, C_out, k):
    """
    Calculate cell volume at time(s) t.

    1. V_eq = V0 * C_in / C_out   (equilibrium volume, always > 0)
    2. V(t) = V_eq + (V0 - V_eq) * exp(-k * t)
       -> starts at V0 (t = 0) and moves smoothly to V_eq as t grows.
    If C_out == C_in then V_eq == V0 and the volume stays constant.
    """
    V_eq = V0 * C_in / C_out
    return V_eq + (V0 - V_eq) * np.exp(-k * t)


# =====================================================================
# MODULE 3: Cell Volume Simulation
# =====================================================================
def run_simulation(params, environments, t):
    """Simulate volume over time for every environment; return dict of numpy arrays."""
    volumes = {}
    for name, C_out in environments.items():
        volumes[name] = volume_model(t, params["V0"], params["C_in"], C_out, params["k"])
    return volumes


def save_simulation_data(t, volumes, filename="simulation_results.csv"):
    """Save time and simulated cell volumes to a CSV file using numpy."""
    env_names = list(volumes.keys())
    data = np.column_stack([t] + [volumes[name] for name in env_names])
    header = "Time_s," + ",".join(f"{name}_um3" for name in env_names)
    np.savetxt(filename, data, delimiter=",", header=header, comments="", fmt="%.4f")
    print(f"Saved numerical results to '{filename}'")


# =====================================================================
# MODULE 4: Data Analysis and Comparison
# =====================================================================
def analyze_results(params, environments, t, volumes):
    """Compute delta V and % change, find the largest change, print summary table."""
    V0 = params["V0"]
    results = {}
    for name, C_out in environments.items():
        V_final = volumes[name][-1]                 # last time point
        dV = V_final - V0                           # absolute change (um^3)
        pct = dV / V0 * 100.0                       # percentage change
        results[name] = {
            "C_out": C_out,
            "direction": water_direction(params["C_in"], C_out),
            "V_initial": V0,
            "V_final": V_final,
            "dV": dV,
            "pct": pct,
        }

    # Environment with the largest absolute % change
    biggest = max(results, key=lambda n: abs(results[n]["pct"]))

    # ---- formatted console table ----
    header = (f"{'Environment':<12}{'C_out (mOsm/L)':>16}{'Water Movement':>20}"
              f"{'V_initial (um^3)':>18}{'V_final (um^3)':>16}{'Change (%)':>12}")
    print("\n" + "=" * len(header))
    print(f"SUMMARY TABLE: Cell Osmosis Simulation (C_in = {params['C_in']:.0f} mOsm/L, t = {t[-1]:.0f} s)")
    print("=" * len(header))
    print(header)
    print("-" * len(header))
    for name, r in results.items():
        print(f"{name:<12}{r['C_out']:>16.1f}{r['direction']:>20}"
              f"{r['V_initial']:>18.2f}{r['V_final']:>16.2f}{r['pct']:>+12.2f}")
    print("=" * len(header))
    print(f"Greatest volume change: {biggest} "
          f"(dV = {results[biggest]['dV']:+.2f} um^3, {results[biggest]['pct']:+.2f} %)\n")
    return results, biggest


# =====================================================================
# MODULE 5: Visualization Dashboard
# =====================================================================
def plot_results(params, environments, t, volumes, results):
    """Create and save Figure 1 (lines) and Figure 2 (grouped bars)."""
    colors = {"Hypotonic": "tab:blue", "Isotonic": "tab:green", "Hypertonic": "tab:red"}

    # ---------- Figure 1: Volume vs Time ----------
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    for name, C_out in environments.items():
        ax1.plot(t, volumes[name], color=colors[name], linewidth=2,
                 label=f"{name} ({C_out:.0f} mOsm/L)")
    ax1.set_xlabel("Time (s)")
    ax1.set_ylabel("Cell Volume (µm³)")
    ax1.set_title("Cell Volume vs. Time in Different Osmotic Environments")
    ax1.grid(True, linestyle="--", alpha=0.6)
    ax1.legend()
    fig1.tight_layout()
    fig1.savefig("fig1_volume_over_time.png", dpi=300)

    # ---------- Figure 2: Initial vs Final volume ----------
    names = list(results.keys())
    initial = [results[n]["V_initial"] for n in names]
    final = [results[n]["V_final"] for n in names]
    x = np.arange(len(names))       # group positions
    width = 0.35                    # bar width

    fig2, ax2 = plt.subplots(figsize=(8, 5))
    bars_i = ax2.bar(x - width / 2, initial, width, label="Initial volume", color="#B0BEC5")
    bars_f = ax2.bar(x + width / 2, final, width, label="Final volume", color="#457B9D")

    # Write the exact value on top of every bar
    for bars in (bars_i, bars_f):
        for bar in bars:
            h = bar.get_height()
            ax2.annotate(f"{h:.2f}", xy=(bar.get_x() + bar.get_width() / 2, h),
                         xytext=(0, 3), textcoords="offset points",
                         ha="center", va="bottom", fontsize=9)

    ax2.set_xticks(x)
    ax2.set_xticklabels(names)
    ax2.set_xlabel("Environment")
    ax2.set_ylabel("Cell Volume (µm³)")
    ax2.set_title("Initial vs. Final Cell Volume")
    ax2.set_ylim(0, max(final + initial) * 1.15)   # headroom for labels
    ax2.grid(True, axis="y", linestyle="--", alpha=0.6)
    ax2.legend()
    fig2.tight_layout()
    fig2.savefig("fig2_initial_vs_final.png", dpi=300)

    plt.show()


# =====================================================================
# MAIN PROGRAM
# =====================================================================
def main():
    params, environments, t = setup_simulation()                          # Module 1
    volumes = run_simulation(params, environments, t)                     # Modules 2-3
    save_simulation_data(t, volumes)                                      # Save CSV output
    results, biggest = analyze_results(params, environments, t, volumes)  # Module 4
    plot_results(params, environments, t, volumes, results)               # Module 5


if __name__ == "__main__":
    main()