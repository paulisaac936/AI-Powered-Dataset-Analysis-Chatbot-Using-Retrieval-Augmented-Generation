import pandas as pd


def load_dataset(file):

    if file.name.endswith(".csv"):
        df = pd.read_csv(file)

    elif file.name.endswith(".xlsx"):
        df = pd.read_excel(file)

    else:
        raise ValueError("Unsupported format")

    return df


def dataframe_to_text(df):

    text = ""

    for i, row in df.iterrows():

        row_text = ""

        for col in df.columns:
            row_text += f"{col}: {row[col]} | "

        text += row_text + "\n"

    return text
def dataframe_to_rows(df):

    rows = []

    for i, row in df.iterrows():

        row_text = ""

        for col in df.columns:
            row_text += f"{col}: {row[col]} | "

        rows.append(row_text)

    return rows