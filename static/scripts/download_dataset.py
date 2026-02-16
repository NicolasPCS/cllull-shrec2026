import argparse
import os
import sys
from kaggle.api.kaggle_api_extended import KaggleApi

# --- CONFIGURATION ---
# Extracted from your links:
# Main: cristianllull/shrec-2026-retrieval-of-high-frequency-geometry
# Sample: cristianllull/shrec-2026-sample-placeholder
MAIN_DATASET_ID = "cristianllull/shrec-2026-retrieval-of-high-frequency-geometry"
SAMPLE_DATASET_ID = "cristianllull/shrec-2026-sample-placeholder"

def authenticate():
    """Checks for credentials and returns the API object."""
    # Check if env vars are set or if the config file exists
    if not os.environ.get('KAGGLE_USERNAME') and not os.environ.get('KAGGLE_KEY'):
        config_path = os.path.expanduser('~/.kaggle/kaggle.json')
        if not os.path.exists(config_path):
            print("Error: Credentials not found.")
            print("Please export KAGGLE_USERNAME and KAGGLE_KEY or place kaggle.json in ~/.kaggle/")
            sys.exit(1)
            
    api = KaggleApi()
    api.authenticate()
    print(f"Logged in and Authenticated.")
    return api

def download_logic(api, dataset_id, is_sample):
    print(f"Target: {dataset_id}")
    
    if is_sample:
        print("Mode: SAMPLE DATA (Lightweight)")
        print("Starting download and extraction...")
        # unzip=True automatically extracts
        # force=True ensures we get the latest version if they re-run it
        api.dataset_download_files(dataset_id, path='.', force=True, quiet=False, unzip=True)
        print("Done. Check 'Data_Sample/' folder (or similar extracted folder).")
        
    else:
        print("Mode: FULL DATASET (17 GB)")
        print("Starting download (Resumable logic handled by API)...")
        
        # unzip=False keeps it as a zip file to prevent disk overflow
        api.dataset_download_files(dataset_id, path='.', force=True, quiet=False, unzip=False)
        
        print("\n" + "-"*50)
        print("DOWNLOAD SUCCESSFUL.")
        print(f"The dataset archive has been saved.")
        print("Unzipping this file requires ~50GB of free disk space.")
        print("To unzip manually, use your system's zip tool.")
        print("-" * 50)

def main():
    parser = argparse.ArgumentParser(description="SHREC 2026 Downloader")
    parser.add_argument('--option', type=str, required=True, 
                        choices=['download_sample', 'download_all'],
                        help="Choose 'download_sample' or 'download_all'")
    
    args = parser.parse_args()
    api = authenticate()

    if args.option == 'download_sample':
        download_logic(api, SAMPLE_DATASET_ID, is_sample=True)
    elif args.option == 'download_all':
        download_logic(api, MAIN_DATASET_ID, is_sample=False)

if __name__ == "__main__":
    main()
