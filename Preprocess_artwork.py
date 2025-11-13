"""
Artwork Data Preprocessing Script
---------------------------------
This script reads an artwork dataset from a CSV file, cleans and standardizes the data,
handles missing values, fixes date inconsistencies, and exports the cleaned dataset 
to a new CSV file (`artworks_clean.csv`).

Author: Zaighum Abbas
"""

from csv import reader, writer

# -----------------------------
# STEP 1: Load the CSV dataset
# -----------------------------
with open("artworks.csv", encoding="utf-8") as opened_file:
    read_file = reader(opened_file)
    moma = list(read_file)

# Separate header and data rows
moma_header = moma[0]
moma = moma[1:]

# -----------------------------
# STEP 2: Remove unwanted characters from multiple columns
# -----------------------------
for row in moma:
    for col_index in [2, 3, 4, 5]:
        row[col_index] = row[col_index].strip("(").strip(")")

# -----------------------------
# STEP 3: Handle missing artist names
# -----------------------------
for row in moma:
    if row[2] == "":
        row[2] = "Unknown"

# Count how many artist entries are "Unknown"
unknown_count = sum(1 for row in moma if row[2] == "Unknown")

# -----------------------------
# STEP 4: Clean date column (usually second last column)
# -----------------------------
for row in moma:
    date = row[-2]
    if date.startswith("-"):
        # Remove leading dash if exists
        row[-2] = date.replace("-", "")

# Characters to remove from date fields
bad_characters = ["(", ")", "c. ", "s", "c."]

# Identify and clean bad characters
for bad_char in bad_characters:
    for row in moma:
        if bad_char in row[-2]:
            row[-2] = row[-2].replace(bad_char, "")

# -----------------------------
# STEP 5: Handle date ranges like "1912-1914"
# -----------------------------
for row in moma:
    if "-" in row[-2]:
        first_part, second_part = row[-2].split("-")[0], row[-2].split("-")[1]
        try:
            # Convert both to integers and replace with average year
            f_part = int(first_part)
            s_part = int(second_part)
            avg = int((f_part + s_part) / 2)
            row[-2] = str(avg)
        except ValueError:
            # Ignore if conversion fails (non-numeric data)
            pass

# -----------------------------
# STEP 6: Track "Unknown" entries in a dictionary
# -----------------------------
unknown = {}
for row in moma:
    if row[2] == "Unknown":
        unknown["Unknown"] = unknown.get("Unknown", 0) + 1

# -----------------------------
# STEP 7: Write cleaned data to a new CSV file
# -----------------------------
with open("artworks_clean.csv", "w", encoding="utf-8", newline="") as f:
    csv_writer = writer(f, delimiter=",")
    csv_writer.writerow(moma_header)
    for row in moma:
        csv_writer.writerow(row)

print("✅ Data cleaned successfully!")
print(f"Unknown artist entries: {unknown_count}")
print("Cleaned file saved as 'artworks_clean.csv'.")