import os
import requests

###############################
# CONFIGURATION
###############################

BASE_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/"
PATH_TO_SAVE = "data/"


###############################
# AUX FUNCTIONS
###############################

def get_data(file_name):
    url = BASE_URL + file_name
    response = requests.get(url)
    if response.status_code == 200:
        return response.content
    else:
        raise Exception(f"Failed to fetch data from {url}. Status code: {response.status_code}")
    
def save_data(file_name, data):
    full_path = os.path.join(PATH_TO_SAVE, file_name)
    with open(full_path, 'wb') as f:
        f.write(data)
    print(f"Data saved to {full_path}")

def generate_file_name(year, month):
    return f"yellow_tripdata_{year:04d}-{month:02d}.parquet"

def file_exists(file_name):
    full_path = os.path.join(PATH_TO_SAVE, file_name)
    return os.path.exists(full_path)


###############################
# MAIN
###############################

if __name__ == "__main__":
    for year in range(2025, 2026):
        for month in range(1, 13):
            file_name = generate_file_name(year, month)
            if not file_exists(file_name):
                data = get_data(file_name)
                save_data(file_name, data)