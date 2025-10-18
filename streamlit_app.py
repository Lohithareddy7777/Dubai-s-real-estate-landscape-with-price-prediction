import streamlit as st
import pandas as pd
import numpy as np
import requests
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import folium
from streamlit_folium import st_folium
st.set_page_config(page_title="Dubai Property Price Predictor",page_icon="🏙️",layout="wide")
@st.cache_data(ttl=3600)
def get_live_exchange_rates():
    try:
        response=requests.get("https://api.exchangerate.host/latest?base=AED")
        data=response.json()
        rates=data.get("rates",{})
        timestamp=data.get("date","unknown")
        selected_currencies={"AED (UAE Dirham)":1.0,"USD (US Dollar)":rates.get("USD",0.2723),"EUR (Euro)":rates.get("EUR",0.2520),"GBP (Pound Sterling)":rates.get("GBP",0.2180),"INR (Indian Rupee)":rates.get("INR",22.70)}
        return selected_currencies,timestamp
    except Exception as e:
        st.warning(f"⚠️ Could not fetch live exchange rates. Using fallback rates. ({e})")
        fallback_rates={"AED (UAE Dirham)":1.0,"USD (US Dollar)":0.2723,"EUR (Euro)":0.2520,"GBP (Pound Sterling)":0.2180,"INR (Indian Rupee)":22.70}
        return fallback_rates,"fallback"
EXCHANGE_RATES,EXCHANGE_DATE=get_live_exchange_rates()
def convert_currency(amount_aed,target_currency_key):
    rate=EXCHANGE_RATES.get(target_currency_key,1.0)
    return amount_aed*rate
@st.cache_data
def load_data():
    df=pd.read_csv("dubai.csv")
    df["Price"]=df["Price"].astype(str).str.replace(",","",regex=False).str.extract(r"(\d+\.?\d*)")[0].astype(float)
    df["Area_sqft_num"]=df["Area_sqft"].astype(str).str.replace(",","",regex=False).str.replace("sqft","",case=False,regex=False).str.extract(r"(\d+\.?\d*)")[0].astype(float)
    df["Beds_num"]=df["Beds"].astype(str).replace("Studio","0").str.extract(r"(\d+)")[0].fillna(0).astype(int)
    df["Baths_num"]=df["Baths"].astype(str).str.extract(r"(\d+)")[0].fillna(0).astype(int)
    df["Locality_reduced"]=df["Address"].astype(str).str.split(",").str[-2].str.strip().fillna("Other")
    return df
df=load_data()
PROPERTY_TYPES=sorted(list(set(df["Type"].unique())|{"Apartment","Villa","Townhouse","Penthouse","Duplex","Studio Apartment","Office Space","Shop","Warehouse","Hotel Apartment","Loft","Bungalow","Full Floor","Land Plot","Retail Unit","Compound Villa","Mansion","Labor Camp"}))
VALID_LABELS={"Type":set(PROPERTY_TYPES),"Furnishing":set(df["Furnishing"].unique()),"Locality_reduced":set(df["Locality_reduced"].unique())}
SAFEST_FALLBACKS={"Type":df["Type"].mode()[0],"Furnishing":df["Furnishing"].mode()[0],"Locality_reduced":"Other"if"Other"in df["Locality_reduced"].unique()else df["Locality_reduced"].mode()[0]}
@st.cache_resource
def train_model(df):
    encoders={}
    df_encoded=df.copy()
    for col in["Type","Furnishing","Locality_reduced"]:
        le=LabelEncoder()
        df_encoded[col]=le.fit_transform(df_encoded[col].astype(str))
        encoders[col]=le
    X=df_encoded[["Beds_num","Baths_num","Area_sqft_num","Type","Furnishing","Locality_reduced"]]
    y=df_encoded["Price"]
    model=RandomForestRegressor(random_state=42,n_estimators=200)
    model.fit(X,y)
    return model,encoders
model,encoders=train_model(df)
LOCATION_FACTORS={"Downtown Dubai":(25.1972,55.2744,1.45),"Business Bay":(25.1853,55.2728,1.25),"Dubai Marina":(25.0800,55.1400,1.40),"Palm Jumeirah":(25.1120,55.1386,1.80),"Jumeirah":(25.2127,55.2660,1.70),"Al Barsha":(25.1063,55.2139,1.10),"Jumeirah Lake Towers":(25.0695,55.1411,1.20),"Arabian Ranches":(25.0463,55.2511,1.30),"Jumeirah Village Circle":(25.0612,55.2145,1.05),"Dubai Silicon Oasis":(25.1250,55.3880,0.95),"International City":(25.1550,55.4100,0.75),"Discovery Gardens":(25.0479,55.1541,0.80),"Al Nahda":(25.2961,55.3663,0.70),"Dubai South":(24.8870,55.1500,0.65),"Karama":(25.2493,55.3047,0.85),"Bur Dubai":(25.2550,55.3000,0.90),"Deira":(25.2713,55.3162,0.85),"Al Qusais":(25.2760,55.3870,0.70),"Muhaisnah":(25.2808,55.4233,0.65),"Mirdif":(25.2205,55.4233,0.80),"Other":(25.2000,55.2700,1.00)}
st.title("🏙️ Dubai Property Price Predictor")
st.write("Estimate property prices and explore Dubai's real estate landscape visually.")
st.markdown("---")
col1,col2=st.columns([0.55,0.45])
with col1:
    st.markdown("### 🏠 Property Details")
    property_type=st.selectbox("🏢 Property Type",PROPERTY_TYPES)
    furnishing=st.selectbox("🛋️ Furnishing",sorted(df["Furnishing"].unique()))
    beds=st.number_input("🛏️ Bedrooms",min_value=0,max_value=15,value=2,step=1)
    baths=st.number_input("🛁 Bathrooms",min_value=1,max_value=15,value=2,step=1)
    area=st.number_input("📏 Area (sqft)",min_value=200,max_value=50000,value=1000,step=100)
    locality=st.selectbox("📍 Locality",sorted(LOCATION_FACTORS.keys()))
    target_currency=st.selectbox("🌍 Display Price In",list(EXCHANGE_RATES.keys()),index=0)
    currency_code=target_currency.split(' ')[0]
input_type=property_type if property_type in VALID_LABELS["Type"]else SAFEST_FALLBACKS["Type"]
input_furnishing=furnishing if furnishing in VALID_LABELS["Furnishing"]else SAFEST_FALLBACKS["Furnishing"]
input_locality=locality if locality in VALID_LABELS["Locality_reduced"]else SAFEST_FALLBACKS["Locality_reduced"]
input_df=pd.DataFrame({"Beds_num":[beds],"Baths_num":[baths],"Area_sqft_num":[area],"Type":[input_type],"Furnishing":[input_furnishing],"Locality_reduced":[input_locality]})
for col,le in encoders.items():
    input_df[col]=input_df[col].apply(lambda x:x if x in le.classes_ else SAFEST_FALLBACKS.get(col,le.classes_[0]))
    input_df[col]=le.transform(input_df[col].astype(str))
predicted_price=model.predict(input_df)[0]
multiplier=LOCATION_FACTORS[locality][2]
adjusted_price_aed=predicted_price*multiplier
adjusted_price_converted=convert_currency(adjusted_price_aed,target_currency)
formatted_price_aed=f"{adjusted_price_aed:,.0f} AED"
formatted_price_converted=f"{adjusted_price_converted:,.0f} {currency_code}"
with col2:
    st.metric(label="💰 Estimated Sale Price (AED)",value=formatted_price_aed)
    if target_currency!="AED (UAE Dirham)":
        st.metric(label=f"💸 Estimated Price ({currency_code})",value=formatted_price_converted)
    st.caption(f"📍 Location factor for {locality}: ×{multiplier}")
    st.caption("*(Rates auto-updated hourly from exchangerate.host)*")
center=[25.2048,55.2708]
m=folium.Map(location=center,zoom_start=11,tiles="cartodb positron")
for place,(lat,lon,factor) in LOCATION_FACTORS.items():
    color="gold"if factor>1.4 else"orange"if factor>1.1 else"lightblue"if factor>=1.0 else"gray"
    popup_text=f"<b>{place}</b><br>Price Factor: ×{factor}"
    folium.CircleMarker(location=(lat,lon),radius=10 if place==locality else 6,color=color,fill=True,fill_color=color,fill_opacity=0.8,popup=popup_text).add_to(m)
selected_coords=LOCATION_FACTORS[locality][:2]
folium.Marker(location=selected_coords,popup=f"<b>{locality}</b><br>Predicted Price: {formatted_price_aed}",icon=folium.Icon(color="blue",icon="home")).add_to(m)
with col2:
    st_data=st_folium(m,width=500,height=450)
st.markdown("---")

