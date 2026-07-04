import pandas as pd


def load_dataset(file_path="data/xy_data.csv"):
    """
    Load the dataset.
    """

    df = pd.read_csv(file_path)

    return df


def get_points(df):
    """
    Return x-y points as numpy array.
    """

    return df[["x", "y"]].values


def dataset_summary(df):
    """
    Display dataset information.
    """

    print("=" * 50)
    print("Dataset Summary")
    print("=" * 50)

    print(f"Rows    : {len(df)}")
    print(f"Columns : {len(df.columns)}")

    print("\nStatistics\n")

    print(df.describe())

    print("\nMissing Values")

    print(df.isnull().sum())

    print("=" * 50)