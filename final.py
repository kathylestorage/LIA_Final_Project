 # final.py
# @ authors: Kathy Le, Melanie Pasternak and Andrea Orozco

from data import load_data, clean_data, describe_data, save_results, sst_col, pH_col
from models import prepare_xy, linear_model, poly_model, compare_models
from plots import scatter_plot, line_plot, density_plot, save_figure

def main ():
    """Runs the whole program: loads and cleans the data, fits the
       regression models, makes the plots and saves the results."""
    # ---- Kathy : load & clean data ----

    raw_df = load_data("realistic_ocean_climate_dataset.csv")
    clean_df = clean_data(raw_df)
    describe_data(clean_df)

    # ---- Melanie: regression models ----
    x, y = prepare_xy(clean_df[sst_col], clean_df[pH_col])
    slope, intercept, y_linear, mae_linear, r2_linear = linear_model(x, y)

    best_degree = 2  # degrees 2, 3, 4 all gave almost the same MAE and R²
    y_poly, mae_poly, r2_poly = poly_model(x, y, best_degree)
    compare_models(slope, intercept, mae_linear, mae_poly, r2_linear, r2_poly)

    # collect results for the plots and the results file
    results = {"x": x, "y_linear": y_linear, "y_poly": y_poly,
               "degree": best_degree, "slope": slope, "intercept": intercept,
               "mae_linear": mae_linear, "mae_poly": mae_poly,
               "r2_linear": r2_linear, "r2_poly": r2_poly}

    # ---- Andrea : plots ----
    fig1 = scatter_plot(clean_df, results)
    save_figure(fig1, "scatter_pH_vs_SST")

    fig2 = line_plot(clean_df)
    save_figure(fig2, "monthly_SST_pH")

    fig3 = density_plot(clean_df, sst_col)
    save_figure(fig3, "density_SST")

    fig4 = density_plot(clean_df, pH_col)
    save_figure(fig4, "density_pH")

    # ---- Kathy: save results ----

    summary = {"slope": slope, "intercept": intercept, "degree": best_degree,
               "mae_linear": mae_linear, "mae_poly": mae_poly}

    save_results(clean_df, summary, "results.csv")


main()
