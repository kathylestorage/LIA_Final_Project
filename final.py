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

    x, y = prepare_xy(clean_df)
    lin_results = linear_model(x, y)

    best_degree = 3 #tested among degrees (2, 3, 4)
    poly_results = poly_model(x, y, best_degree)

    #Adjust if compare_models expects a combined dict/list of results
    results = {"linear": lin_results, "poly": poly_results}
    compare_models(results)

    # ---- Andrea : plots ----

    #Adjust fig variables/arguments if scatter_plot or line_plot return/don't return a figure
    scatter_fig = scatter_plot(clean_df, results)
    save_figure(scatter_fig, "scatter_plot.png")

    line_fig = line_plot(clean_df)
    save_figure(line_fig, "line_plot.png")

    #Replace "numeric_column_name" with the actual column name used for density_plot
    density_fig = density_plot(clean_df, "numeric_column_name")
    save_figure(density_fig, "density_plot.png")


    # ---- Kathy: save results ----

    save_results(clean_df, results, "results.csv")

    pass

if __name__ == "__main__":
    main()