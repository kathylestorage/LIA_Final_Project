""" plots.py
Person C: data visualization
@author: Andrea Orozco

Every plot function builds a matplotlib figure and returns it.
main.py then passes the figure to the function save_figure()

Expected inputs from person A and B:
df: cleaned pandas dataframe
results: dict produced by models
"""

import os
import matplotlib
matplotlib.use("Agg")  # saves plots directly to image file, doesn't open new window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# column names in the cleaned data (check if Kathy has the same variables)
date_col = 'Date'
sst_col = 'SST (°C)'
pH_col = 'pH Level'

output_folder = 'figures'

def scatter_plot(df, results):
    """Scatter of pH vs SST with the linear and polynomial fits on top"""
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

def line_plot(df):
    """Line plot of monthly mean SST and pH over time (two y-axes).

    Monthly averages are used since the raw weekly points come from different locations
    and look very noisy as a line.
    Returns the matplotlib figure.
    """
    data = df[[date_col, sst_col, pH_col]].copy()
    data[date_col] = pd.to_datetime(data[date_col])
    monthly = data.set_index(date_col).resample("MS").mean()

    fig, ax1 = plt.subplots(figsize=(10,5.5))
    line1 = ax1.plot(monthly.index, monthly[sst_col], color='red',
                     linewidth=1.8, label="Mean SST(°C)")
    ax1.set_xlabel("Date(year)")
    ax1.set_ylabel("Mean sea surface temperature(°C)", color='red')
    ax1.tick_params(axis='y', labelcolor='red')
    ax1.grid(alpha=0.3)

    ax2 = ax1.twinx()
    line2 = ax2.plot(monthly.index, monthly[pH_col], color='blue',
                     linewidth=1.8, label="Mean pH")

    ax2.set_ylabel("Mean ocean pH", color='blue')
    ax2.tick_params(axis='y', labelcolor='blue')

    lines = line1 + line2
    ax1.legend(lines, [ln.get_label() for ln in lines], loc='upper left')
    ax1.set_title("Monthly Mean Sea Surface Temperature and pH, 2015-2023")
    fig.tight_layout()
    return fig

def density_plot(df, column):
    """Density plot of one numeric column using seaborn.kdeplot().
    column: name of the column to plot (can be SST or pH level, etc.)
    Returns the matplotlib figure.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.kdeplot(data=df, x=column, fill=True, color='teal', ax=ax,
                label=f"Mean = {df[column].mean():.2f}")

    ax.set_title(f"Distribution of {column}")
    ax.set_xlabel(column)
    ax.set_ylabel("Density")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    return fig

def save_figure(fig, name):
    """Save a figure as figures/<name>.png for the report.

    Creates the folder if needed, closes the figure to free memory and returns the
    path of the saved file.
    """
    os.makedirs(output_folder, exist_ok=True)
    path = os.path.join(output_folder, f"{name}.png")
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {path}")
    return path



 
