# 🖼️ Artwork Data Preprocessing Project

## 📌 Project Overview
This project performs **data preprocessing and cleaning** on an artwork dataset (`artworks.csv`).  
The goal is to prepare the data for further analysis or visualization by handling missing values, cleaning text, and standardizing date formats.

---

## ⚙️ Features / Steps Performed
1. **Load CSV Data**
   - Reads the `artworks.csv` file using Python’s built-in `csv` module.

2. **Remove Unwanted Characters**
   - Removes parentheses `()` from several columns.
   - Cleans date fields by removing unwanted characters such as `(`, `)`, `c.`, and `s`.

3. **Handle Missing Values**
   - Replaces empty artist names with `"Unknown"`.

4. **Fix Invalid Dates**
   - Handles date ranges (e.g., `"1912-1914"`) by converting them to their **average year**.
   - Removes unwanted symbols from the date column.

5. **Count Missing Entries**
   - Counts and stores the number of `"Unknown"` artist records.

6. **Export Cleaned Data**
   - Saves the cleaned dataset into a new CSV file:  
     ```
     artworks_clean.csv
     ```

---

## 🧰 Technologies Used
- **Python 3**
- **CSV module (`csv.reader`, `csv.writer`)**

---

## 📂 File Descriptions
| File | Description |
|------|--------------|
| `artworks.csv` | Raw input dataset containing artwork information |
| `artworks_clean.csv` | Cleaned version after preprocessing |
| `preprocess_artworks.py` | Python script used for data preprocessing |

---

## 🚀 How to Run the Script

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/artwork-preprocessing.git
   cd artwork-preprocessing
