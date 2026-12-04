""" plots.py
@author: Andrea Orozco
"""

import os
import matplotlib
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

def line_plot(df):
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
    os.makedirs(output_folder, exist_ok=True)
    path = os.path.join(output_folder, f"{name}.png")
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {path}")
    return path



 