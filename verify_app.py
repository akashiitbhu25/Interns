from utils import load_data, calculate_metrics

print("Loading data...")
df = load_data()
print("Data loaded. Columns:", df.columns.tolist())
print("Head:\n", df.head())
print("Metrics:", calculate_metrics(df))
