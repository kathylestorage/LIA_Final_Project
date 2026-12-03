""" plots.py
# @author: Andrea Orozco
"""

import os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

date_col = 'Date'
sst_col = 'SST'
pH_col = 'pH Level'

output_folder = 'figures'

def scatter_plot(df, results):
    x = np.asarray(results['x']).ravel()
    order = np.argsort(x)
    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.scatter(df[sst_col], df[pH_col], s=18, alpha=0.5, color='blue',
               label = "Observed Data")
    ax.plot(x[order], np.asarray(results['y_linear']).ravel()[order],
            color = 'red', linewidth=2,
            label = f"Linear fit(R² = {results['r2_linear']:.3f})")
    ax.plot(x[order], np.asarray(results['y_poly']).ravel()[order],
            color = 'green', linewidth=2, linestyle='dashed',
            label= f"Polynomial fit, degree {results['degree']}"
            f"(R² = {results['r2_poly']:.3f})")

    ax.set_title("Ocean pH vs Sea Surface Temperature")
    ax.set_xlabel("Sea surface temperature(°C)")
    ax.set_ylabel("Ocean pH")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    return fig





 