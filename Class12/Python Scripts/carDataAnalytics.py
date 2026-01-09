# Question: Menu driven program for data manipulation and data analytics on car advertisement data
# Name - ADITYA BHARDWAJ
# Section - D2
# Roll No - 08
# Course – B TECH
# Branch – CSE

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ---------------- CONSTANTS ----------------
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_ANALYSIS = BASE_DIR / "CSV Files" / "car_ad.csv"
CSV_VISUAL = BASE_DIR / "CSV Files" / "Aditya_csv.csv"
IMAGES_DIR = BASE_DIR / "images"
CSV_ENCODING = "latin1"

IMAGES_DIR.mkdir(exist_ok=True)

# ---------------- LOAD FUNCTIONS ----------------
def loadCsv(path):
    return pd.read_csv(path, encoding=CSV_ENCODING)

# ---------------- DATA MANIPULATION ----------------
def dataManipulationMenu(df):
    while True:
        print("\nData Manipulation Menu")
        print("1. Display Top 5 Records")
        print("2. Display Bottom 5 Records")
        print("3. Display Shape")
        print("4. Display Columns")
        print("5. Back")

        ch = int(input("Enter choice: "))

        if ch == 1:
            print(df.head())
        elif ch == 2:
            print(df.tail())
        elif ch == 3:
            print("Shape:", df.shape)
        elif ch == 4:
            print("Columns:", df.columns)
        elif ch == 5:
            break
        else:
            print("Invalid choice")

# ---------------- DATA ANALYTICS ----------------
def exportAnalytics(df):
    print("\nGenerating graphs...")

    # Bar: Car vs Price
    plt.figure(figsize=(12, 6))
    plt.bar(df["Car"], df["Price"])
    plt.title("Car Prices Comparison")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "car_vs_price.png")
    plt.close()

    # Bar: Year vs Price
    plt.figure(figsize=(12, 6))
    plt.bar(df["Year"], df["Price"])
    plt.title("Car Prices by Year")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "year_vs_price.png")
    plt.close()

    # Histogram: Year
    plt.figure(figsize=(10, 6))
    plt.hist(df["Year"], bins=20, edgecolor="black")
    plt.title("Year Frequency")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "year_histogram.png")
    plt.close()

    # Histogram: Price
    plt.figure(figsize=(10, 6))
    plt.hist(df["Price"], bins=20, edgecolor="black")
    plt.title("Price Frequency")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "price_histogram.png")
    plt.close()

    # Pie: Model Frequency
    model_counts = df["Model"].value_counts()
    plt.figure(figsize=(8, 8))
    plt.pie(model_counts, labels=model_counts.index, startangle=140)
    plt.title("Model Frequency")
    plt.savefig(IMAGES_DIR / "model_frequency.png")
    plt.close()

    # Pie: Top 5 Cars
    top_5 = df["Car"].value_counts().head(5)
    plt.figure(figsize=(8, 8))
    plt.pie(top_5, labels=top_5.index, startangle=140)
    plt.title("Top 5 Car Brands")
    plt.savefig(IMAGES_DIR / "top_5_cars.png")
    plt.close()

    print("All analytics exported to 'images/' folder successfully!")

# ---------------- MAIN MENU ----------------
analysis_df = loadCsv(CSV_ANALYSIS)
visual_df = loadCsv(CSV_VISUAL)

while True:
    print("\nMAIN MENU")
    print("1. Manipulate Data")
    print("2. Export Data Analytics (Graphs)")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        dataManipulationMenu(analysis_df)
    elif choice == 2:
        exportAnalytics(visual_df)
    elif choice == 3:
        print("Program exited.")
        break
    else:
        print("Invalid choice")
