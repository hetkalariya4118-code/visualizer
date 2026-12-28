
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
class SalesDataAnalyzer:

    def __init__(self):
        self.df = None

    def __del__(self):
        pass

    def load_data(self,file_path="C:\\Users\\Admin\\Downloads\\titanic.csv"):
        try:
            self.df = pd.read_csv("C:\\Users\\Admin\\Downloads\\titanic.csv")
            print("\nDataset loaded successfully!")
            print(self.df.head())
        except FileNotFoundError:
            print("File not found. Please enter correct file path.")
        except Exception as e:
            print("Error:", e)

    def explore_data(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        while True:
            print("\n===== EXPLORE DATA =====")
            print("1. Display first 5 rows")
            print("2. Display last 5 rows")
            print("3. Display column names")
            print("4. Display data types")
            print("5. Display basic info")
            print("6. Back")

            choice = input("Enter choice: ")

            if choice == "1":
                print(self.df.head())

            elif choice == "2":
                print(self.df.tail())

            elif choice == "3":
                print(self.df.columns.tolist())

            elif choice == "4":
                print(self.df.dtypes)

            elif choice == "5":
                self.df.info()
                print(self.df.describe(include="all"))

            elif choice == "6":
                break

            else:
                print("Invalid choice.")

    def clean_data(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        while True:
            print("\n===== HANDLE MISSING DATA =====")
            print("1. Display rows with missing values")
            print("2. Fill missing values with mean")
            print("3. Drop rows with missing values")
            print("4. Replace missing values with specific value")
            print("5. Back")

            choice = input("Enter choice: ")

            if choice == "1":
                print(self.df[self.df.isnull().any(axis=1)])

            elif choice == "2":
                numeric_columns = self.df.select_dtypes(include=np.number).columns

                for col in numeric_columns:
                    self.df[col] = self.df[col].fillna(self.df[col].mean())

                print("Missing values filled with mean.")

            elif choice == "3":
                self.df.dropna(inplace=True)
                print("Missing rows dropped successfully.")

            elif choice == "4":
                value = input("Enter replacement value: ")
                self.df.fillna(value, inplace=True)
                print("Missing values replaced successfully.")

            elif choice == "5":
                break

            else:
                print("Invalid choice.")

            if choice in ["1", "2", "3", "4"]:
                print("\nRemaining missing values:")
                print(self.df.isnull().sum())

    def mathematical_operations(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        numeric_columns = self.df.select_dtypes(include=np.number).columns.tolist()

        if not numeric_columns:
            print("No numeric columns found.")
            return

        print("\nAvailable Numeric Columns:")
        print(numeric_columns)

        col = input("Enter column name: ")

        if col not in numeric_columns:
            print("Invalid column name.")
            return

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = input("Enter choice: ")

        try:
            value = float(input("Enter number: "))

            if choice == "1":
                self.df[col] = self.df[col] + value

            elif choice == "2":
                self.df[col] = self.df[col] - value

            elif choice == "3":
                self.df[col] = self.df[col] * value

            elif choice == "4":
                if value == 0:
                    print("Cannot divide by zero.")
                    return
                self.df[col] = self.df[col] / value

            else:
                print("Invalid choice.")
                return

            print("Operation completed successfully.")
            print(self.df.head())

        except ValueError:
            print("Please enter a valid number.")

    def combine_data(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        print("\n1. Combine using another CSV")
        print("2. Merge using common column")
        choice = input("Enter choice: ")

        try:
            path = input("Enter second CSV file path: ")
            new_df = pd.read_csv(path)

            if choice == "1":
                self.df = pd.concat([self.df, new_df], ignore_index=True)
                print("Data combined successfully.")

            elif choice == "2":
                common = list(set(self.df.columns) & set(new_df.columns))

                print("Common columns:", common)

                col = input("Enter common column name: ")

                if col not in common:
                    print("Invalid column.")
                    return

                self.df = pd.merge(self.df, new_df, on=col)
                print("Data merged successfully.")

            else:
                print("Invalid choice.")
                return

            print(self.df.head())

        except FileNotFoundError:
            print("File not found.")

        except Exception as e:
            print("Error:", e)

    def split_data(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        print("\nAvailable Columns:")
        print(self.df.columns.tolist())

        col = input("Enter column name for splitting: ")

        if col not in self.df.columns:
            print("Invalid column.")
            return

        value = input("Enter value for splitting: ")

        try:
            first = self.df[self.df[col] == value]
            second = self.df[self.df[col] != value]

            first.to_csv("split_data_1.csv", index=False)
            second.to_csv("split_data_2.csv", index=False)

            print("Data split successfully.")
            print("Files saved as split_data_1.csv and split_data_2.csv")

        except Exception as e:
            print("Error:", e)

    def search_sort_filter(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        while True:
            print("\n===== SEARCH, SORT AND FILTER =====")
            print("1. Search")
            print("2. Sort")
            print("3. Filter")
            print("4. Back")

            choice = input("Enter choice: ")

            if choice == "1":
                col = input("Enter column name: ")

                if col not in self.df.columns:
                    print("Invalid column.")
                    continue

                value = input("Enter search value: ")

                result = self.df[
                    self.df[col].astype(str).str.contains(
                        value, case=False, na=False
                    )
                ]

                print(result)

            elif choice == "2":
                col = input("Enter column name: ")

                if col not in self.df.columns:
                    print("Invalid column.")
                    continue

                result = self.df.sort_values(by=col)
                print(result)

            elif choice == "3":
                numeric_columns = self.df.select_dtypes(
                    include=np.number
                ).columns.tolist()

                print("Numeric columns:", numeric_columns)

                col = input("Enter column name: ")

                if col not in numeric_columns:
                    print("Invalid numeric column.")
                    continue

                try:
                    value = float(input("Enter minimum value: "))
                    result = self.df[self.df[col] >= value]
                    print(result)
                except ValueError:
                    print("Enter a valid number.")

            elif choice == "4":
                break

            else:
                print("Invalid choice.")

    def aggregate_functions(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        numeric = self.df.select_dtypes(include=np.number)

        if numeric.empty:
            print("No numeric columns found.")
            return

        print("\n1. Sum")
        print("2. Mean")
        print("3. Count")
        print("4. Minimum")
        print("5. Maximum")

        choice = input("Enter choice: ")

        if choice == "1":
            print(numeric.sum())

        elif choice == "2":
            print(numeric.mean())

        elif choice == "3":
            print(numeric.count())

        elif choice == "4":
            print(numeric.min())

        elif choice == "5":
            print(numeric.max())

        else:
            print("Invalid choice.")

    def statistical_analysis(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        numeric = self.df.select_dtypes(include=np.number)

        if numeric.empty:
            print("No numeric columns found.")
            return

        print("\n===== STATISTICAL ANALYSIS =====")
        print("\nDescribe:")
        print(numeric.describe())

        print("\nMean:")
        print(numeric.mean())

        print("\nMedian:")
        print(numeric.median())

        print("\nStandard Deviation:")
        print(numeric.std())

        print("\nVariance:")
        print(numeric.var())

        print("\nPercentile:")
        print(numeric.quantile(0.25))

        print("\nCorrelation:")
        print(numeric.corr())

        print("\nUnique Values:")
        for col in numeric.columns:
            print(col, ":", numeric[col].nunique())

    def create_pivot_table(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        print("\nAvailable Columns:")
        print(self.df.columns.tolist())

        index_col = input("Enter index column: ")
        value_col = input("Enter value column: ")

        if index_col not in self.df.columns:
            print("Invalid index column.")
            return

        if value_col not in self.df.columns:
            print("Invalid value column.")
            return

        if not pd.api.types.is_numeric_dtype(self.df[value_col]):
            print("Value column must be numeric.")
            return

        try:
            pivot = pd.pivot_table(
                self.df,
                index=index_col,
                values=value_col,
                aggfunc=["sum", "mean", "count"]
            )

            print("\nPivot Table:")
            print(pivot)

        except Exception as e:
            print("Error:", e)

    def visualize_data(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        while True:
            print("\n===== DATA VISUALIZATION =====")
            print("1. Bar Plot")
            print("2. Line Plot")
            print("3. Scatter Plot")
            print("4. Pie Chart")
            print("5. Histogram")
            print("6. Stack Plot")
            print("7. Heatmap")
            print("8. Box Plot")
            print("9. Back")

            choice = input("Enter choice: ")

            try:
                if choice == "9":
                    break

                if choice == "7":
                    numeric = self.df.select_dtypes(include=np.number)

                    if numeric.empty:
                        print("No numeric columns found.")
                        continue

                    sns.heatmap(numeric.corr(), annot=True, cmap="coolwarm")
                    plt.title("Correlation Heatmap")

                elif choice == "8":
                    numeric = self.df.select_dtypes(include=np.number)

                    if numeric.empty:
                        print("No numeric columns found.")
                        continue

                    numeric.plot(kind="box", figsize=(10, 6))
                    plt.title("Box Plot")

                elif choice == "4":
                    print("Available Columns:")
                    print(self.df.columns.tolist())

                    col = input("Enter column name: ")

                    if col not in self.df.columns:
                        print("Invalid column.")
                        continue

                    data = self.df[col].value_counts()

                    data.plot(
                        kind="pie",
                        autopct="%1.1f%%",
                        figsize=(7, 7)
                    )

                    plt.title("Pie Chart")
                    plt.ylabel("")

                elif choice == "5":
                    numeric = self.df.select_dtypes(include=np.number)

                    if numeric.empty:
                        print("No numeric columns found.")
                        continue

                    col = input("Enter column name: ")

                    if col not in numeric.columns:
                        print("Invalid column.")
                        continue

                    plt.hist(self.df[col].dropna(), bins=10)
                    plt.xlabel(col)
                    plt.ylabel("Frequency")
                    plt.title("Histogram")

                elif choice in ["1", "2", "3"]:
                    print("Available Columns:")
                    print(self.df.columns.tolist())

                    x = input("Enter x-axis column name: ")
                    y = input("Enter y-axis column name: ")

                    if x not in self.df.columns or y not in self.df.columns:
                        print("Invalid column name.")
                        continue

                    if not pd.api.types.is_numeric_dtype(self.df[y]):
                        print("Y-axis column must be numeric.")
                        continue

                    if choice == "1":
                        plt.figure(figsize=(8, 5))
                        plt.bar(self.df[x].astype(str), self.df[y])
                        plt.xlabel(x)
                        plt.ylabel(y)
                        plt.title("Bar Plot")

                    elif choice == "2":
                        plt.figure(figsize=(8, 5))
                        plt.plot(self.df[x], self.df[y], marker="o")
                        plt.xlabel(x)
                        plt.ylabel(y)
                        plt.title("Line Plot")

                    elif choice == "3":
                        if not pd.api.types.is_numeric_dtype(self.df[x]):
                            print("X-axis column must be numeric.")
                            continue

                        plt.figure(figsize=(8, 5))
                        plt.scatter(self.df[x], self.df[y])
                        plt.xlabel(x)
                        plt.ylabel(y)
                        plt.title("Scatter Plot")

                elif choice == "6":
                    numeric = self.df.select_dtypes(include=np.number)

                    if len(numeric.columns) < 2:
                        print("At least two numeric columns are required.")
                        continue

                    plt.stackplot(
                        range(len(numeric)),
                        *[numeric[col].fillna(0) for col in numeric.columns],
                        labels=numeric.columns
                    )

                    plt.legend(loc="upper left")
                    plt.title("Stack Plot")

                else:
                    print("Invalid choice.")
                    continue

                plt.tight_layout()
                plt.show()

            except Exception as e:
                print("Visualization Error:", e)

    def save_visualization(self):
        if self.df is None:
            print("Please load dataset first.")
            return

        filename = input("Enter file name (e.g. sales_plot.png): ")

        if not filename.lower().endswith((".png", ".jpg", ".jpeg")):
            print("Please enter a PNG, JPG or JPEG file name.")
            return

        try:
            plt.savefig(filename)
            print("Visualization saved successfully as", filename)
            plt.close()

        except Exception as e:
            print("Error:", e)


def main():

    analyzer = SalesDataAnalyzer()

    while True:

        print("\n========== Data Analysis & Visualization Program ==========")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")

        print("============================================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            path = input("Enter the path of the dataset (CSV file): ")
            analyzer.load_data(path)

        elif choice == "2":
            analyzer.explore_data()

        elif choice == "3":
            while True:
                print("\n===== DATAFRAME OPERATIONS =====")
                print("1. Mathematical Operations")
                print("2. Combine Data")
                print("3. Split Data")
                print("4. Search, Sort and Filter")
                print("5. Aggregate Functions")
                print("6. Create Pivot Table")
                print("7. Back")

                op = input("Enter choice: ")

                if op == "1":
                    analyzer.mathematical_operations()

                elif op == "2":
                    analyzer.combine_data()

                elif op == "3":
                    analyzer.split_data()

                elif op == "4":
                    analyzer.search_sort_filter()

                elif op == "5":
                    analyzer.aggregate_functions()

                elif op == "6":
                    analyzer.create_pivot_table()

                elif op == "7":
                    break

                else:
                    print("Invalid choice.")

        elif choice == "4":
            analyzer.clean_data()

        elif choice == "5":
            analyzer.statistical_analysis()

        elif choice == "6":
            analyzer.visualize_data()

        elif choice == "7":
            analyzer.save_visualization()

        elif choice == "8":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
