import pandas as pd
from config import data_path


def load_data():

    print("=" * 60)
    print("LOADING DATA")
    print("=" * 60)

    print(f"Data Folder : {data_path}")

    csv_files = sorted(data_path.glob("*.csv"))

    print(f"CSV Files Found : {len(csv_files)}")

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {data_path}"
        )

    dataframes = []

    for file in csv_files:

        print(f"Loading -> {file.name}")

        df = pd.read_csv(file)

        dataframes.append(df)

    combined_df = pd.concat(
        dataframes,
        ignore_index=True
    )

    print("\nAll datasets loaded successfully.")
    print(f"Shape : {combined_df.shape}")

    return combined_df