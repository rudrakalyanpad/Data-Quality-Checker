import pandas as pd
import numpy as np
import io

class DataQualityChecker:
    """
    A class to perform data quality checks on a pandas DataFrame.
    """
    def __init__(self, df: pd.DataFrame):
        """
        Initializes the DataQualityChecker with a DataFrame.

        Args:
            df (pd.DataFrame): The DataFrame to be checked.
        """
        self.df = df

    def generate_report(self):
        """
        Performs all data quality checks and prints a formatted summary.
        """
        print("--- Data Quality Report ---")
        self._initial_inspection()
        self._dataframe_overview()
        self._null_value_check()
        self._duplicate_check()
        self._data_type_summary()
        self._numeric_column_summary()
        self._correlation_matrix()
        self._outlier_detection()
        self._categorical_column_summary()
        self._time_series_summary()
        print("--- End of Report ---")

    def _initial_inspection(self):
        """Prints the head, tail, and info of the DataFrame."""
        print("\n--- Initial Data Inspection ---")
        print("\n-- First 5 Rows (Head) --")
        print(self.df.head())
        print("\n-- Last 5 Rows (Tail) --")
        print(self.df.tail())
        print("\n-- DataFrame Info --")
        # Capture info() output to a string
        buffer = io.StringIO()
        self.df.info(buf=buffer)
        s = buffer.getvalue()
        print(s)

    def _dataframe_overview(self):
        """Prints the shape and memory usage of the DataFrame."""
        print("\n--- DataFrame Overview ---")
        print(f"Shape (rows, columns): {self.df.shape}")
        print(f"Memory Usage: {self.df.memory_usage(deep=True).sum()} bytes")

    def _null_value_check(self):
        """Calculates and prints the number of null values for each column."""
        print("\n--- Null Value Check ---")
        null_counts = self.df.isnull().sum()
        if null_counts.sum() == 0:
            print("No null values found.")
        else:
            for col, count in null_counts.items():
                if count > 0:
                    print(f"Column '{col}': {count} null values")

    def _duplicate_check(self):
        """Reports the total number of duplicate rows."""
        print("\n--- Duplicate Row Check ---")
        duplicate_rows = self.df.duplicated().sum()
        print(f"Total duplicate rows: {duplicate_rows}")

    def _data_type_summary(self):
        """Lists each column and its data type."""
        print("\n--- Data Type Summary ---")
        for col, dtype in self.df.dtypes.items():
            print(f"Column '{col}': {dtype}")

    def _numeric_column_summary(self):
        """Provides descriptive statistics, skewness, and kurtosis for numeric columns."""
        print("\n--- Numeric Column Summary ---")
        numeric_cols = self.df.select_dtypes(include=np.number)
        if numeric_cols.empty:
            print("No numeric columns found.")
        else:
            print("-- Descriptive Statistics --")
            print(numeric_cols.describe())
            print("\n-- Skewness --")
            print(numeric_cols.skew())
            print("\n-- Kurtosis --")
            print(numeric_cols.kurt())


    def _correlation_matrix(self):
        """Computes and displays the correlation matrix for numeric columns."""
        print("\n--- Correlation Matrix ---")
        numeric_cols = self.df.select_dtypes(include=np.number)
        if not numeric_cols.empty:
            correlation_matrix = numeric_cols.corr()
            print(correlation_matrix)
        else:
            print("No numeric columns to compute correlation.")

    def _outlier_detection(self):
        """Detects and reports outliers in numeric columns using the IQR method."""
        print("\n--- Outlier Detection (IQR Method) ---")
        numeric_cols = self.df.select_dtypes(include=np.number)
        if not numeric_cols.empty:
            for col in numeric_cols.columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                outliers = self.df[(self.df[col] < lower_bound) | (self.df[col] > upper_bound)]
                if not outliers.empty:
                    print(f"Column '{col}': Found {len(outliers)} potential outliers.")
                else:
                    print(f"Column '{col}': No significant outliers detected.")
        else:
            print("No numeric columns for outlier detection.")

    def _categorical_column_summary(self):
        """Provides a summary of categorical columns, including unique values and value counts."""
        print("\n--- Categorical Column Summary ---")
        categorical_cols = self.df.select_dtypes(include=['object', 'category'])
        if not categorical_cols.empty:
            for col in categorical_cols.columns:
                print(f"\n-- Column: {col} --")
                print(f"Number of unique values: {self.df[col].nunique()}")
                print("Value Counts (Top 5):")
                value_counts = self.df[col].value_counts().nlargest(5)
                print(value_counts)
        else:
            print("No categorical columns found.")

    def _time_series_summary(self):
        """Provides a summary of time-series data if a datetime column is present."""
        print("\n--- Time-Series Summary ---")
        # Attempt to find a datetime column
        date_col = None
        for col in self.df.columns:
            if pd.api.types.is_datetime64_any_dtype(self.df[col]):
                date_col = col
                break
        
        if date_col:
            print(f"Found datetime column: '{date_col}'")
            print(f"Date Range: {self.df[date_col].min()} to {self.df[date_col].max()}")
            print("\n-- Transactions per Year --")
            print(self.df[date_col].dt.year.value_counts().sort_index())
        else:
            print("No datetime column found for time-series analysis.")


# Example Usage
if __name__ == "__main__":
    # Define the path to the local Excel file
    file_path = r"C:\Users\rudra\Downloads\practise\Online Retail.xlsx"
    
    try:
        # Load the Excel file into a DataFrame
        sample_df = pd.read_excel(file_path)
        print(f"Successfully loaded the dataset from {file_path}")
        
        # Ensure 'InvoiceDate' is in datetime format for time-series analysis
        if 'InvoiceDate' in sample_df.columns:
            sample_df['InvoiceDate'] = pd.to_datetime(sample_df['InvoiceDate'])

        # Instantiate the checker and generate the report
        checker = DataQualityChecker(sample_df)
        checker.generate_report()

    except FileNotFoundError:
        print(f"Error: The file was not found at the specified path: {file_path}")
    except Exception as e:
        print(f"An error occurred while loading or processing the file: {e}")
