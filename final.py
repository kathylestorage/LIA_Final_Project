# main.py
# @ authors: Kathy Le, Melanie Pasternak and Andrea Orozco

from data import load_data, clean_data, describe_data, save_results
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


    # ---- Andrea : plots ----


    # ---- Kathy: save results ----

    summary = {"slope": slope, "intercept": intercept, "degree": best_degree,
               "mae_linear": mae_linear, "mae_poly": mae_poly}

    save_results(clean_df, summary, "results.csv")

if __name__ == "__main__":
    main()