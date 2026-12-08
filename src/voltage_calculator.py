
"""Computational engine for electrochemical cell voltage calculations."""

import math
from numbers import Integral, Real

FARADAY_CONSTANT = 96485.33212  # C/mol


def calculate_cell_potential(delta_g, n_electrons, energy_unit="J/mol"):
    """
    Calculate the reversible thermodynamic cell potential.

    Parameters
    ----------
    delta_g : real number
        Gibbs free-energy change per mole of reaction.
    n_electrons : positive integer
        Number of electrons transferred per reaction.
    energy_unit : str
        Energy unit: "J/mol" or "kJ/mol".

    Returns
    -------
    float
        Reversible cell potential in volts.
    """

    if isinstance(delta_g, bool) or not isinstance(delta_g, Real):    #this check ensures delta_g is a real number and not a boolean
        raise TypeError("delta_g must be a real number.")

    if not math.isfinite(float(delta_g)):                             #this check ensures delta_g is finite (not infinity or NaN)
        raise ValueError("delta_g must be finite.")

    if isinstance(n_electrons, bool) or not isinstance(n_electrons, Integral): #this check ensures n_electrons is an integer and not a boolean
        raise TypeError("n_electrons must be an integer.")

    if n_electrons <= 0:
        raise ValueError("n_electrons must be positive.")            #this check ensures n_electrons is a positive integer

    if not isinstance(energy_unit, str):
        raise TypeError("energy_unit must be a string.")             #this check ensures energy_unit is a string
  
    unit = energy_unit.strip().lower()                               #this line normalizes the energy_unit string to lowercase and removes leading/trailing whitespace

    if unit == "j/mol":
        delta_g_j = float(delta_g)
    elif unit == "kj/mol":
        delta_g_j = float(delta_g) * 1000
    else:
        raise ValueError(
            "Unsupported energy unit. Use 'J/mol' or 'kJ/mol'."
        )

    return -delta_g_j / (int(n_electrons) * FARADAY_CONSTANT)
