import streamlit as st
import requests
import google.generativeai as genai
from datetime import date

# -------------------- CONFIG --------------------
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# -------------------- ADD YOUR API KEYS HERE --------------------
SERPAPI_KEY = "ed096815b07cf164a817c41ce03ca1fe6668d93f7fd7cfe255f5e612ed300050"
GEMINI_API_KEY = "AIzaSyCm7CXOj05FowgBSUCcTlqFR5euQlHoTLs"

# -------------------- GEMINI SETUP --------------------
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
.big-title{
    text-align:center;
    font-size:48px;
    font-weight:800;
    color:#ff5a36;
}
.sub-title{
    text-align:center;
    font-size:18px;
    color:#666;
    margin-bottom:25px;
}
.card{
    background:#f8f9fa;
    border:1px solid #ddd;
    border-radius:14px;
    padding:18px;
    margin-bottom:15px;
}
</style>
""", unsafe_allow_html=True)

# -------------------- TITLE --------------------
st.markdown("<div class='big-title'>✈️ AI Travel Planner</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='sub-title'>Flights • Hotels • Restaurants • Personalized Itinerary</div>",
    unsafe_allow_html=True
)

# -------------------- INPUTS --------------------
col1, col2 = st.columns(2)

with col1:
    source = st.text_input("Departure Airport Code", "BOM")
    destination = st.text_input("Destination Airport Code", "DEL")
    departure_date = st.date_input("Departure Date", date.today())

with col2:
    return_date = st.date_input("Return Date", date.today())
    days = st.slider("Trip Duration (Days)", 1, 14, 5)
    budget = st.selectbox("Budget", ["Economy", "Standard", "Luxury"])

travel_theme = st.selectbox(
    "Travel Theme",
    ["Solo", "Couple", "Family", "Adventure"]
)

hotel_pref = st.selectbox(
    "Hotel Preference",
    ["Any", "3 Star", "4 Star", "5 Star"]
)

activities = st.text_area(
    "Activities You Enjoy",
    "Historical places, local food, nightlife, beaches, shopping"
)

# -------------------- FUNCTIONS --------------------
def get_flights():
    url = "https://serpapi.com/search.json"

    params = {
        "engine": "google_flights",
        "departure_id": source,
        "arrival_id": destination,
        "outbound_date": str(departure_date),
        "return_date": str(return_date),
        "currency": "INR",
        "hl": "en",
        "api_key": SERPAPI_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=20)
        data = response.json()
        return data.get("best_flights", [])
    except:
        return []

def ask_gemini(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

# -------------------- BUTTON --------------------
if st.button("🚀 Generate Travel Plan"):

    # -------- Flights --------
    with st.spinner("Fetching flights..."):
        flights = get_flights()

    st.subheader("✈️ Cheapest Flights")

    if flights:
        for f in flights[:3]:
            price = f.get("price", "N/A")
            duration = f.get("total_duration", "N/A")

            airline = "Unknown"
            dep_time = "N/A"
            arr_time = "N/A"

            if "flights" in f and len(f["flights"]) > 0:
                airline = f["flights"][0].get("airline", "Unknown")
                dep_time = f["flights"][0]["departure_airport"].get("time", "N/A")
                arr_time = f["flights"][-1]["arrival_airport"].get("time", "N/A")

            st.markdown(f"""
            <div class="card">
                <h4>{airline}</h4>
                <p><b>Departure:</b> {dep_time}</p>
                <p><b>Arrival:</b> {arr_time}</p>
                <p><b>Duration:</b> {duration} mins</p>
                <h3>₹ {price}</h3>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("No flights found. Check airport codes, dates, or SerpAPI key.")

    # -------- Hotels --------
    st.subheader("🏨 Hotels & Restaurants")

    hotel_prompt = f"""
    Suggest best hotels and restaurants in {destination}.

    Budget: {budget}
    Hotel Preference: {hotel_pref}
    Travel Theme: {travel_theme}

    Give:
    1. Top hotels
    2. Top restaurants
    3. Areas to stay
    """

    hotel_result = ask_gemini(hotel_prompt)
    st.write(hotel_result)

    # -------- Itinerary --------
    st.subheader("🗺️ Personalized Itinerary")

    itinerary_prompt = f"""
    Create a detailed {days}-day travel itinerary for {destination}.

    Traveler Type: {travel_theme}
    Budget: {budget}
    Activities: {activities}

    Include:
    - Day wise plan
    - Morning / Afternoon / Night
    - Food recommendations
    - Local transport tips
    - Money saving tips
    """

    itinerary = ask_gemini(itinerary_prompt)
    st.write(itinerary)

    st.success("Trip Plan Generated Successfully!")