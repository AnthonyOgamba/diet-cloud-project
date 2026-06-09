from azure.storage.blob import BlobServiceClient
import pandas as pd
import json
import os

def process_nutritional_data():

    # Read local CSV (simulating Blob Storage access)
    df = pd.read_csv("All_Diets.csv")

    # Calculate average macronutrients
    avg_macros = df.groupby("Diet_type")[["Protein(g)", "Carbs(g)", "Fat(g)"]].mean()

    # Convert to JSON format
    result = avg_macros.reset_index().to_dict(orient="records")

    # Create folder if missing
    os.makedirs("simulated_nosql", exist_ok=True)

    # Save results
    with open("simulated_nosql/results.json", "w") as f:
        json.dump(result, f, indent=4)

    print("Data processed successfully.")
    print("Results saved to simulated_nosql/results.json")

if __name__ == "__main__":
    process_nutritional_data()
