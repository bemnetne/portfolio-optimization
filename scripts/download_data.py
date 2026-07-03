import sys
from pathlib import Path

PROJECT_ROOT = Path.cwd().parent
sys.path.append(str(PROJECT_ROOT))
from src.data_loader import download_all_assets, combine_assets

TICKERS = ["TSLA", "BND", "SPY"]
START_DATE = "2015-01-01"
END_DATE = "2026-06-30"


def main():
    
    # download_all_assets(
    #     tickers=TICKERS,
    #     start_date=START_DATE,
    #     end_date=END_DATE,
    # )


    

    asset_data = download_all_assets(
        TICKERS,
        START_DATE,
        END_DATE,
    )

    combined_df = combine_assets(asset_data)
    combined_df.to_csv("data/raw/combined_assets.csv", index=False)


if __name__ == "__main__":
    main()
