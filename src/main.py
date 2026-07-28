from load_data import load_data
from clean_data import clean_dataset
from eda import generate_eda_report
from visualization import generate_visualization


# Load Dataset
df = load_data()

# Clean Dataset
df_clean = clean_dataset(df)

# Perform EDA
generate_eda_report(df_clean)

# Create Visualizations
generate_visualization(df_clean)