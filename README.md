# 🏙️ Dubai Property Price Predictor

This project is a **Streamlit web app** that helps you estimate property prices across different areas in Dubai.  
It uses a machine learning model trained on real data to predict prices based on things like location, property type, number of bedrooms, and size.  
You can also view prices in multiple currencies and explore Dubai’s real estate map interactively.

---

## 💡 What This App Does

- Predicts property prices using a **Random Forest model**
- Cleans and processes the input data automatically
- Converts prices into different currencies (AED, USD, EUR, GBP, INR) using **live exchange rates**
- Shows an **interactive map** of Dubai with price multipliers for popular neighborhoods
- Lets you customize property details such as:
  - Type of property (Apartment, Villa, etc.)
  - Furnishing type  
  - Number of bedrooms and bathrooms  
  - Area in square feet  
  - Locality  

---

## 🧠 How the Model Works

The app uses a **RandomForestRegressor** trained on the dataset `dubai.csv`.  
Before training, the data is cleaned — text and symbols are removed from numerical columns, and categorical data (like “Type” or “Furnishing”) is encoded numerically.  

Each area in Dubai has a **price multiplier** that adjusts the prediction based on location.  
For example, a property in **Palm Jumeirah** will naturally be priced higher than one in **International City**, even if other details are the same.

---

## 📍 Areas Covered

A few of the key localities include:

- Downtown Dubai  
- Business Bay  
- Dubai Marina  
- Palm Jumeirah  
- Al Barsha  
- Jumeirah  
- Mirdif  
- Deira  
- Bur Dubai  
- International City  

Each locality has its own **latitude, longitude, and price factor**, which are shown visually on the map.

---

## ⚙️ How to Run the App

1. **Download or clone** the project folder.  
2. Make sure the file `dubai.csv` is in the same folder as `streamlit_app.py`.  
3. Install the required libraries:

   ```bash
   pip install streamlit pandas numpy scikit-learn requests folium streamlit-folium
   ```

4. Run the app:

   ```bash
   streamlit run streamlit_app.py
   ```

5. Open the link shown in your terminal — usually `http://localhost:8501`.

---

## 🗂️ About the Dataset

Your `dubai.csv` file should have columns like:

| Column | Description |
|--------|--------------|
| Type | Property type (e.g., Apartment, Villa, Studio) |
| Price | Listing price (may contain commas or text) |
| Area_sqft | Property area in square feet |
| Beds | Number of bedrooms |
| Baths | Number of bathrooms |
| Address | Property address |
| Furnishing | Furnishing status (Furnished, Unfurnished, etc.) |

The app automatically cleans this data, so you don’t need to worry about formatting issues.

---

## 💱 Currency Conversion

Exchange rates are fetched live from **exchangerate.host** every hour.  
If the connection fails, the app safely switches to preset fallback rates.  
Supported currencies:
- AED (UAE Dirham)  
- USD (US Dollar)  
- EUR (Euro)  
- GBP (Pound Sterling)  
- INR (Indian Rupee)

---

## 🧩 App Structure Overview

| Section | Purpose |
|----------|----------|
| Data Loading | Reads and cleans the Dubai dataset |
| Model Training | Encodes data and fits a Random Forest model |
| User Input | Collects property details |
| Price Prediction | Calculates AED price and converts it |
| Map Visualization | Displays localities with color-coded markers |

---

## 🧰 Libraries Used

- Streamlit  
- Pandas  
- NumPy  
- Scikit-learn  
- Requests  
- Folium  
- Streamlit-Folium  

---

## 🌟 Example Output

- **Predicted Price:** 1,250,000 AED  
- **Converted Price (INR):** ₹28,375,000  
- **Location Factor:** ×1.25 (for Business Bay)  
- Interactive Dubai map showing your selected locality  

---

## 👩‍💻 Author

**Lohitha Reddy Yarram**  
Machine Learning & Data Science Enthusiast | Frontend Developer  

---

## 🚀 Future Plans

- Add rent prediction functionality  
- Include more real estate datasets  
- Integrate Dubai Land Department data  
- Show price trends over time  
- Add heatmaps and better UI visualizations  

---

## 📄 License

This project is released under the **MIT License**.  
You’re free to use, modify, and share it — just give credit where it’s due.
