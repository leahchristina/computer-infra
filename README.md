# Computer Infrastructure Assignment

This repository contains my work for the Computer Infrastructure module.
The project downloads hourly stock-market data, saves the data as CSV
files and creates plots comparing changes in share prices.

## Repository Contents

- `problems.ipynb`: explanations and solutions for the assessment problems.
- `stocks.py`: downloads stock data and creates the corresponding plot.
- `data/`: contains generated CSV data.
- `plots/`: contains generated PNG plots.
- `.github/workflows/stocks.yml`: runs the analysis every Wednesday.
- `requirements.txt`: lists the required Python packages.

## Setup

Clone the repository:

```bash
git clone https://github.com/leahchristina/computer-infra.git
cd computer-infra

Install the required packages:
``` bash
python -m pip install -r requirements.txt
```

## Running the Analysis

Make the script executable
```bash
chmod +x stocks.py
```

Run it with:
```bash
./stocks.py
```
The script saves a timestamped CSV file in **data** and a timestamped PNG plot in **plots**.

## Running the Notebook

Open **problems.ipynb** in Jupyter Notebook or Visual Studio Code. Restart the kernal and run all cells from top to bottom. 

## Automation

The GitHub Actions workflow runs the stock analysis every Wednesday at 09:00 UTC. It can also be started manually from the Actions tab.

## Author
Leah Curran