# ✈️ AI-Powered Travel Planner

An intelligent, multi-agent travel concierge that automates the planning of your dream vacation. This platform fetches real-time flight data, researches local attractions, and builds a comprehensive, schedule-optimized itinerary tailored to your budget and preferences.

---

## 🤖 The Planning Swarm

Three specialized agents collaborate to design your perfect trip:

1. **Researcher Agent**
   - Deep-dives into the destination's climate, culture, and safety.
   - Curates must-visit landmarks and local hidden gems based on your interests.

2. **Hotel & Restaurant Finder**
   - Identifies highly-rated accommodations near your planned activities.
   - Discovers top-tier dining options matching your preferred cuisine.

3. **Planner Agent**
   - The master orchestrator that synthesizes flights, research, and stays.
   - Builds a day-by-day itinerary with scheduled activities and cost estimates.

---

## ✨ Key Features

- **Live Flight Search:** Direct integration with Google Flights via SerpAPI to find the top 3 cheapest options.
- **Dynamic Itineraries:** Generates multi-day schedules considering departure/arrival times and travel themes (Adventure, Solo, Family, etc.).
- **Interactive Flight Cards:** Professional UI cards with airline details, timings, and pricing.
- **Personalized Recommendations:** Factors in budget levels (Economy, Standard, Luxury) and hotel ratings.
- **Travel Toolkit:** Includes travel preferences, budget filters, and activity planning.

---

## 🛠️ Tech Stack

- **Model:** Gemini AI
- **Framework:** Python
- **External APIs:** Google Search & Google Flights (SerpAPI)
- **UI:** Streamlit
- **Language:** Python

---

## 🚀 How to Run

### 1. Install Required Libraries

```bash
pip install streamlit requests google-generativeai
```

### 2. Configure API Keys

Inside your Python file:

```python
SERPAPI_KEY = "YOUR_SERPAPI_KEY"
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

- Get SerpAPI key from: https://serpapi.com/
- Get Gemini key from: https://aistudio.google.com/

### 3. Launch App

```bash
streamlit run app.py
```

### 4. Start Planning

Enter:

- Departure / Destination IATA codes (e.g. BOM, DEL, DXB)
- Dates
- Budget
- Travel theme
- Activities

Then click **Generate Travel Plan**.

---

## 📌 Example Use Cases

- Weekend trip planning  
- Honeymoon itinerary generation  
- Family vacations  
- Solo backpacking ideas  
- Budget travel planning  
- Food & nightlife exploration

---

## 🔮 Future Improvements

- Hotel booking links  
- Weather forecast integration  
- Currency converter  
- PDF trip export  
- Maps integration  
- Multi-city itinerary planner

---

## 👨‍💻 Author

**Piyush Mehra**

---

### Your Personalized Journey, Planned by Intelligence ✈️
