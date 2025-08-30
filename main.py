import pandas as pd

# Extractor class to handle data extraction from a CSV file
class Extractor:
        def __init__(self, file_path):
                self.file_path = file_path

        def extract_data(self):
            dataframe = pd.read_csv(self.file_path)
            print("Data extraction successful.")
            return dataframe

# Transformer class to handle data transformation 
class Transformer:
        def __init__(self, dataframe):
              self.df = dataframe.copy()

        def transform_data(self):
                print("Starting data transformation...")
              

# Extracting data from the specified CSV file
file_path = 'Data/censo_brasileiro_2022.csv'
extractor = Extractor(file_path)
try:
       extracted_data = extractor.extract_data()
except FileNotFoundError as e:
        print(f"File not found at  {file_path}")
except Exception as e:
       print(f"An unexpected error occurred: {e}")
if extracted_data is not None:
       print(extracted_data.head())

