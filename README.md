# Electrochemical Cell Voltage Simulator

### Exploring the Relationship Between Gibbs Free Energy and Cell Potential

## Overview

This project explores the thermodynamic relationship between Gibbs free-energy change and electrochemical cell potential through computational modelling and an interactive simulation tool.

The work is based on the thermodynamic relationship:

\[
\Delta G = -nFE_{\mathrm{cell}}
\]

where \(\Delta G\) is the Gibbs free-energy change per mole of reaction, \(n\) is the number of electrons transferred, \(F\) is the Faraday constant, and \(E_{\mathrm{cell}}\) is the reversible thermodynamic cell potential.

The project combines a Python-based computational engine, numerical investigation, scientific visualisation and an interactive simulator called **ElectroVolt**.

## Scientific Foundation

The cell potential is calculated using:

\[
E_{\mathrm{cell}}=-\frac{\Delta G}{nF}
\]

The Faraday constant is taken as:

\[
F = 96485.33212\ \mathrm{C\,mol^{-1}}
\]

The sign of Gibbs free-energy change determines the thermodynamic direction of the reaction as written:

- \(\Delta G < 0\): The forward reaction is thermodynamically favourable.
- \(\Delta G = 0\): The system is at thermodynamic equilibrium.
- \(\Delta G > 0\): The forward reaction is thermodynamically unfavourable.

## Project Objectives

1. Implement the Gibbs free-energy and cell-potential relationship computationally.
2. Examine how changes in Gibbs free energy influence cell potential.
3. Investigate the mathematical influence of electron-transfer number.
4. Compare numerical voltage-energy gradients with theoretical predictions.
5. Develop an interactive simulator for exploring thermodynamic cell potential.

## Computational Methodology

The computational investigation examines Gibbs free-energy changes ranging from \(-300\) to \(+300\ \mathrm{kJ\,mol^{-1}}\).

The relationship between Gibbs free energy and cell potential is investigated for electron-transfer numbers of 1, 2, 3 and 4.

Numerical linear regression is used to determine the voltage-energy gradient for each electron-transfer number. These gradients are compared with the theoretical relationship:

\[
\frac{\partial E_{\mathrm{cell}}}{\partial \Delta G}
=
-\frac{1000}{nF}
\]

when Gibbs free energy is expressed in \(\mathrm{kJ\,mol^{-1}}\).

## Key Results

The computational investigation demonstrates:

- A linear relationship between Gibbs free-energy change and reversible cell potential.
- A negative voltage-energy gradient for all investigated electron-transfer numbers.
- An inverse relationship between the magnitude of the gradient and electron-transfer number.
- Agreement between numerical and theoretical gradients to the displayed precision.

The calculated gradients are:

| Electron-transfer number | Voltage-energy gradient (V/kJ mol⁻¹) |
|---:|---:|
| 1 | −0.010364 |
| 2 | −0.005182 |
| 3 | −0.003455 |
| 4 | −0.002591 |

The linear regression produced \(R^2 = 1.000000\) for each electron-transfer number, as expected from the linear relationship used to generate the computational dataset.

## ElectroVolt: Interactive Simulator

ElectroVolt is an interactive tool that allows users to explore the thermodynamic relationship between Gibbs free energy and cell potential.

Its features include:

- Adjustable Gibbs free-energy input.
- Selectable electron-transfer number.
- Energy-unit selection between J/mol and kJ/mol.
- Automatic energy-unit conversion while preserving the physical cell potential.
- Real-time calculation of reversible cell potential.
- Dynamic voltage-energy visualisation.
- Thermodynamic interpretation of the calculated result.

The simulator uses the computational engine implemented in `src/voltage_calculator.py`.

## Reference Calculation: Daniell Cell

The Daniell cell provides a reference for checking the computational implementation.

The overall reaction is:

\[
\mathrm{Zn(s)+Cu^{2+}(aq)\rightarrow Zn^{2+}(aq)+Cu(s)}
\]

Using rounded standard reduction potentials:

\[
E^\circ_{\mathrm{cell}}=0.340-(-0.763)=1.103\ \mathrm{V}
\]

The corresponding Gibbs free-energy change is approximately:

\[
\Delta G^\circ=-212.926\ \mathrm{kJ\,mol^{-1}}
\]

For \(n=2\), the computational engine gives approximately \(1.1034\ \mathrm{V}\), consistent with the reference value within the precision of the rounded potentials.

## Project Structure

```text
electrochemical-cell-voltage-simulator/
│
├── README.md
├── requirements.txt
│
├── figures/
│   ├── cell_potential_vs_gibbs_energy_different_electron_numbers.png
│   └── gibbs_free_energy_vs_cell_potential.png
│
├── notebooks/
│   ├── electrochemical_voltage_simulator.ipynb
│   └── interactive_voltage _simulator.ipynb
│
└── src/
    └── voltage_calculator.py
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/electrochemical-cell-voltage-simulator.git
cd electrochemical-cell-voltage-simulator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Launch Jupyter

```bash
jupyter notebook
```

### 4. Explore the notebooks

- `electrochemical_voltage_simulator.ipynb` contains the scientific investigation and computational analysis.
- `interactive_voltage _simulator.ipynb` contains the ElectroVolt interactive simulator.

Run the simulator notebook cells in order.

## Model Assumptions and Limitations

The model calculates the reversible thermodynamic cell potential from Gibbs free-energy change and electron-transfer number.

It does not directly simulate reaction kinetics, electrode overpotentials, internal resistance, mass transport or battery degradation.

Consequently, the calculated potential should not be interpreted as a prediction of the actual terminal voltage of a working battery.

The computational datasets used in the investigation are generated from the governing thermodynamic equation. Their agreement with theoretical gradients demonstrates mathematical and computational consistency, rather than independent experimental validation.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- SciPy
- Jupyter Notebook
- ipywidgets

## Project Motivation

This project was developed to strengthen the computational understanding of electrochemical thermodynamics and explore the use of scientific programming in battery-related applications.

It represents an initial step towards computational research in electrochemistry and battery materials.

---

**Author:** Hamphrey Tumusiime  
**Project Area:** Computational Materials Science and Electrochemistry