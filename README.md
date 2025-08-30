# Populational Data Pipeline (Censo)

This project provides a basic ETL (Extract, Transform, Load) pipeline structure in Python for processing data from a CSV file. It is specifically set up to handle data from the `censo_brasileiro_2022.csv` file. The pipeline is designed with a modular, object-oriented approach, using separate classes for data extraction and transformation.

The goal here is to take a deeper dive into object-oriented programming within a context that is closer to my daily work, using a scenario common to a data engineer's routine.

## 🚀 Features

-   **Modular Design**: Separate classes for `Extractor` and `Transformer` to handle distinct stages of the ETL process.
-   **Data Extraction**: Reads data efficiently from CSV files using the `pandas` library.
-   **Error Handling**: Includes a `try-except` block to gracefully handle `FileNotFoundError` and other potential exceptions during data extraction.
-   **Scalable Structure**: The `Transformer` class provides a clear placeholder for future data cleaning, manipulation, and feature engineering logic.

## 📋 Prerequisites

Before you begin, ensure you have Python (version 3.6 or higher) installed on your system. This script relies on the `pandas` library.

## ⚙️ Installation

1.  Clone this repository or download the script to your local machine.

2.  Install the required `pandas` library using pip:
    ```bash
    pip install pandas
    ```

## 📂 Project Structure

For the script to run correctly, your files should be organized as follows:
├── Data/
│   └── censo_brasileiro_2022.csv
└── etl_script.py  # <-- Your Python script

## ▶️ How to Run

1.  Make sure the dataset `censo_brasileiro_2022.csv` is located inside the `Data/` directory.

2.  If your CSV file has a different name or path, update the `file_path` variable in the script:
    ```python
    file_path = 'Data/your_new_file.csv'
    ```

3.  Execute the script from your terminal:
    ```bash
    python etl_script.py
    ```

### Expected Output

If the execution is successful, you will see a confirmation message followed by the first five rows of the DataFrame:
```bash
Data extraction successful.
column1  column2  column3 ...
0      val1     val2     val3 ...
1      val1     val2     val3 ...
2      val1     val2     val3 ...
3      val1     val2     val3 ...
4      val1     val2     val3 ...
```

If the file is not found, the script will print an informative error:<br>
```` 
File not found at  Data/censo_brasileiro_2022.csv
````
## 🛠️ Code Structure Explained

### `Extractor` Class
This class is responsible for the **Extract** phase of the ETL pipeline.
-   `__init__(self, file_path)`: Initializes the extractor with the path to the CSV file.
-   `extract_data(self)`: Reads the CSV file using `pandas.read_csv()` and returns a DataFrame.

### `Transformer` Class
This class is designed for the **Transform** phase.
-   `__init__(self, dataframe)`: Initializes the transformer with the extracted DataFrame.
-   `transform_data(self)`: A placeholder method where all data cleaning, filtering, aggregation, and feature engineering logic should be implemented. **(Currently empty)**

## 💡 Future Improvements

This project serves as a foundational template. Here are some ways it could be extended:

-   **Implement Transformation Logic**: Add data processing steps (e.g., handling missing values, changing data types, creating new columns) inside the `transform_data` method.
-   **Create a `Loader` Class**: Implement a third class, `Loader`, to handle the **Load** phase, which could involve saving the transformed DataFrame to a new CSV file, a database, or a data warehouse.
-   **Add Logging**: Incorporate a logging library (like Python's `logging`) to record the pipeline's status, successes, and errors for better monitoring.
-   **Use a Configuration File**: Move hardcoded variables like the `file_path` to a configuration file (e.g., `config.ini` or `.env`) to make the script more flexible.
