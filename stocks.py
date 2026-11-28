#!/usr/bin/env python3

"""
Download hourly stock-market data and create a performance plot.

The script downloads five days of hourly data for NVIDIA, Broadcom,
Arm, AMD and IBM. It saves the data as a timestamped CSV file in the
data folder and creates a timestamped plot in the plots folder.
"""

from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf


# Repository folders
ROOT = Path(__file__).resolve().parent
DATA_FOLDER = ROOT / "data"
PLOTS_FOLDER = ROOT / "plots"

# Stock symbols
TICKERS = ["NVDA", "AVGO", "ARM", "AMD", "IBM"]


def get_data():
    """Download five days of hourly stock data and save it as a CSV file."""

    # Download the latest hourly data
    data = yf.download(
        tickers=TICKERS,
        period="5d",
        interval="1h",
        group_by="ticker"
    )

    # Stop if no data was returned
    if data.empty:
        raise RuntimeError("No stock data was downloaded.")

    # Create the data folder if it does not exist
    DATA_FOLDER.mkdir(exist_ok=True)

    # Create a timestamped filename
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    data_file = DATA_FOLDER / f"{timestamp}.csv"

    # Save the downloaded data
    data.to_csv(data_file)

    print(f"Data saved to: {data_file}")

    return data_file


def plot_data(data_file=None):
    """Create and save a percentage-change plot from the stock data."""

    # If no file is supplied, use the most recent CSV file
    if data_file is None:
        csv_files = list(DATA_FOLDER.glob("*.csv"))

        if not csv_files:
            raise FileNotFoundError(
                "No CSV files were found in the data folder."
            )

        data_file = max(
            csv_files,
            key=lambda file: file.stat().st_mtime
        )

    print(f"Loading: {data_file}")

    # Read the downloaded data
    data = pd.read_csv(
        data_file,
        header=[0, 1],
        index_col=0,
        parse_dates=True
    )

    # DataFrame to store percentage changes
    pct_change_df = pd.DataFrame(index=data.index)

    # Calculate percentage change in each closing price
    for ticker in TICKERS:
        close_prices = data[(ticker, "Close")]

        if close_prices.empty:
            raise ValueError(f"No closing-price data found for {ticker}.")

        first_price = close_prices.iloc[0]

        pct_change_df[ticker] = (
            (close_prices - first_price) / first_price
        ) * 100

    # Create the plots folder if it does not exist
    PLOTS_FOLDER.mkdir(exist_ok=True)

    # Create a timestamped plot filename
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    plot_file = PLOTS_FOLDER / f"{timestamp}.png"

    # Create the chart
    plt.figure(figsize=(12, 6))

    for ticker in TICKERS:
        plt.plot(
            pct_change_df.index,
            pct_change_df[ticker],
            label=ticker,
            linewidth=2
        )

    # Get the date range from the downloaded data
    start_date = pct_change_df.index.min().strftime("%Y-%m-%d")
    end_date = pct_change_df.index.max().strftime("%Y-%m-%d")

    plt.title(
        f"Percentage Change in Share Price "
        f"({start_date} to {end_date})"
    )
    plt.xlabel("Date and Time")
    plt.ylabel("Percentage Change (%)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    # Save and close the chart
    plt.savefig(plot_file)
    plt.close()

    print(f"Plot saved to: {plot_file}")

    return pct_change_df


def main():
    """Run the complete data-download and plotting workflow."""

    data_file = get_data()
    plot_data(data_file)


if __name__ == "__main__":
    main()