import os
import pandas as pd
from pathlib import Path

def convert_all_csv_to_parquet(raw_dir, interim_dir):
    raw_path = Path(raw_dir)
    interim_path = Path(interim_dir)
    
    interim_path.mkdir(parents=True, exist_ok=True)
    
    csv_files = list(raw_path.glob("*.csv"))
    
    if not csv_files:
        print(f"No CSV files found in {raw_dir}")
        return
        
    print(f"Found {len(csv_files)} CSV files to convert.")
    
    for csv_file in csv_files:
        print(f"Processing {csv_file.name}...")
        try:
            df = pd.read_csv(csv_file, low_memory=False)
            
            parquet_filename = csv_file.with_suffix('.parquet').name
            parquet_file = interim_path / parquet_filename
            
            df.to_parquet(parquet_file, index=False)
            print(f"Successfully converted to {parquet_filename}")
        except Exception as e:
            print(f"Error processing {csv_file.name}: {e}")

if __name__ == "__main__":
    current_file_path = Path(__file__).resolve()
    project_root = current_file_path.parent.parent.parent
    
    raw_dir = project_root / "data" / "raw"
    interim_dir = project_root / "data" / "interim"
    
    convert_all_csv_to_parquet(raw_dir, interim_dir)
