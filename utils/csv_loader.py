import pandas as pd

def load_csv(file_path):
    df = pd.read_csv(file_path)

    documents = []

    for _, row in df.iterrows():
        text = " | ".join([f"{col}: {row[col]}" for col in df.columns])
        documents.append(text)

    return documents