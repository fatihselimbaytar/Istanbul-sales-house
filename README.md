# 🏠 Istanbul House Finder

A desktop application for browsing, filtering, and analyzing real estate listings in Istanbul.

Built with **Python**, **Pandas**, **NumPy**, **Matplotlib**, and **Tkinter**.

---

## 📸 Screenshots

### Main Screen — Filter & Listings Table
<!-- Suggested filename: screenshots/main_screen.png -->
![Main Screen](screenshots/main_screen.png)

---

### Filter Panel (Price, Area, Room, District, Age, Floor)
<!-- Suggested filename: screenshots/filters.png -->
![Filter Panel](screenshots/filters.png)

---

### Statistics Charts
<!-- TODO: Add a screenshot of the 6-panel statistics window here -->
<!-- Suggested filename: screenshots/charts.png -->
![Charts](screenshots/charts.png)

---

## ✨ Features

- **Smart Filtering** — Filter listings by price range, area, number of rooms, district, maximum building age, and floor range
- **Sortable Table** — Click any column header to sort ascending/descending
- **Detail Popup** — Double-click any row to see full listing details including price per m²
- **6-Panel Statistics Dashboard:**
  - 💰 Price distribution histogram
  - 📍 Average price by district (horizontal bar chart)
  - 🛏 Room type distribution (donut chart)
  - 📐 Area vs. Price scatter plot by district
  - 🏗 Building age distribution with average line
  - 📊 Listing count by district
- **CSV Support** — Load your own dataset or use the built-in sample data
- **Dark UI** — Clean, modern dark theme throughout

---

## 🗂 Project Structure

```
Istanbul sales house/
│
├── main.py                  # Main application
├── data
├    ├── data.csv       # Your dataset (optional — see below)
└── README.md
├── screenshots
     ├── main_screen.png 
     ├── filters.png 
     ├── charts.png
```

---

## 📋 Requirements

- Python 3.8+
- pandas
- numpy
- matplotlib

Install dependencies:

```bash
pip install pandas numpy matplotlib
```

---

## ▶️ Running the App

```bash
python main.py
```

---

## 📂 Using Your Own Dataset

Place a file named `istanbul_evler.csv` in the **same folder** as `main.py`.

The CSV must have these columns:

| Column | Type | Description |
|--------|------|-------------|
| `Price` | int / float | Sale price in Turkish Lira (₺) |
| `Room` | int | Number of rooms (e.g. 3 means 3+1) |
| `Area` | int / float | Area in square meters (m²) |
| `Age` | int | Building age in years |
| `Location` | str | District name (e.g. Kadıköy) |
| `Floor` | int | Floor number |

**Example row:**
```
Price,Room,Area,Age,Location,Floor
3100000,3,110,31,Adalar,2
```

> ⚠️ If no CSV is found, the app auto-generates 300 sample listings for demonstration.

---

## 🖱 How to Use

1. **Run** `main.py`
2. **Fill in** any filters you want (leave blank to ignore that filter)
3. **Click 🔍 Ara** to search
4. **Click ↩ Sıfırla** to reset all filters
5. **Double-click** any row to see its full details
6. **Click 📊 Grafik** to open the statistics dashboard

---

## 🛠 Tech Stack

| Library | Purpose |
|---------|---------|
| `tkinter` | Desktop GUI |
| `ttk` | Styled table (Treeview) |
| `pandas` | Data loading and filtering |
| `numpy` | Sample data generation |
| `matplotlib` | Charts and statistics |

---

## 📌 Notes

<!-- TODO: Add your name or contact info below if you'd like to include attribution -->
- Developed as a personal portfolio / mini project
- Data is either user-supplied via CSV or randomly generated for demo purposes
- All prices are in Turkish Lira (₺)




















