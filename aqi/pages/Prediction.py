# # import streamlit as st
# # import numpy as np
# # import pandas as pd
# # import joblib
# # import requests
# # from datetime import datetime, timedelta

# # # ================================
# # # CONFIG
# # # ================================
# # st.set_page_config(page_title="AQI Monitor", layout="wide")

# # API = "f1a84cec8ce821803f922fc4d119f07ee16d6bd7"

# # FEATURES = ["PM2.5","PM10","NO2","SO2","CO","O3"]

# # # ================================
# # # LOAD MODEL
# # # ================================
# # @st.cache_resource
# # def load():
# #     return joblib.load("future_model.pkl"), joblib.load("future_scaler.pkl")

# # model, scaler = load()

# # # ================================
# # # FETCH DATA
# # # ================================
# # def fetch(city):
# #     url = f"https://api.waqi.info/feed/{city}/?token={API}"
# #     res = requests.get(url).json()

# #     if res["status"] != "ok":
# #         return None

# #     iaqi = res["data"]["iaqi"]

# #     return {
# #         "PM2.5": iaqi.get("pm25",{}).get("v"),
# #         "PM10": iaqi.get("pm10",{}).get("v"),
# #         "NO2": iaqi.get("no2",{}).get("v"),
# #         "SO2": iaqi.get("so2",{}).get("v"),
# #         "CO": iaqi.get("co",{}).get("v"),
# #         "O3": iaqi.get("o3",{}).get("v"),
# #     }

# # # ================================
# # # LOGIC
# # # ================================
# # def predict(sub):
# #     df = pd.DataFrame([sub])
# #     return float(model.predict(scaler.transform(df))[0])

# # def category(aqi):
# #     if aqi<=50: return "GOOD","#00e676"
# #     elif aqi<=100: return "SATISFACTORY","#aeea00"
# #     elif aqi<=200: return "MODERATE","#ffca28"
# #     elif aqi<=300: return "POOR","#ff7043"
# #     else: return "SEVERE","#ff1744"

# # def forecast(sub):
# #     base = predict(sub)
# #     return [round(base + np.random.uniform(-15,15),1) for _ in range(7)]

# # def get_days():
# #     today = datetime.today()
# #     return [(today+timedelta(days=i)).strftime("%a") for i in range(7)]

# # # ================================
# # # STYLING (FIXED PROPERLY)
# # # ================================
# # st.markdown("""
# # <style>

# # /* Background */
# # .stApp {
# #     background: #f1f5f9;
# # }

# # /* Title */
# # h1 {
# #     text-align: center;
# # }

# # /* AQI MAIN CARD */
# # .big-card {
# #     background: linear-gradient(135deg,#1e293b,#312e81);
# #     padding: 40px;
# #     border-radius: 20px;
# #     text-align: center;
# #     color: white !important;
# # }

# # /* SOLUTIONS */
# # .solution {
# #     background: white;
# #     padding: 15px;
# #     border-radius: 12px;
# #     text-align: center;
# #     color: #111827;
# # }

# # /* HEALTH */
# # .health {
# #     background: linear-gradient(135deg,#1e293b,#0f172a);
# #     padding: 20px;
# #     border-radius: 15px;
# #     color: white !important;
# # }

# # /* FORECAST */
# # .forecast {
# #     background: linear-gradient(135deg,#1e293b,#0f172a);
# #     padding: 20px;
# #     border-radius: 15px;
# #     text-align: center;
# #     color: white !important;
# # }

# # /* FORCE WHITE TEXT INSIDE DARK CARDS */
# # .big-card *,
# # .health *,
# # .forecast * {
# #     color: white !important;
# # }

# # </style>
# # """, unsafe_allow_html=True)

# # # ================================
# # # HEADER
# # # ================================
# # st.markdown("<h1>🌫️ AQI MONITOR</h1>", unsafe_allow_html=True)

# # col1,col2,col3 = st.columns([1,2,1])

# # with col2:
# #     city = st.text_input("Enter City", placeholder="e.g. Delhi, Mumbai, Kolkata")
# #     check = st.button("Check AQI")

# # # ================================
# # # MAIN
# # # ================================
# # if check:

# #     sub = fetch(city)

# #     if not sub:
# #         st.error("City not found")
# #     else:
# #         aqi = max([v for v in sub.values() if v is not None])
# #         pred = round(predict(sub),1)
# #         cat,color = category(aqi)

# #         # ================= AQI CARD =================
# #         st.markdown(f"""
# #         <div class="big-card">
# #             <h2>{city.upper()}</h2>
# #             <h1 style="font-size:80px;color:{color}">{aqi}</h1>
# #             <h4>{cat}</h4>
# #             <p>Tomorrow: {pred}</p>
# #         </div>
# #         """, unsafe_allow_html=True)

# #         # ================= SOLUTIONS =================
# #         st.markdown("## 🛡️ Solutions")

# #         s1,s2,s3,s4 = st.columns(4)

# #         s1.markdown('<div class="solution">😷 N95 Mask<br><b>Must</b></div>', unsafe_allow_html=True)
# #         s2.markdown('<div class="solution">🏠 Stay Indoors<br><b>Must</b></div>', unsafe_allow_html=True)
# #         s3.markdown('<div class="solution">🧴 Air Purifier<br><b>Turn On</b></div>', unsafe_allow_html=True)
# #         s4.markdown('<div class="solution">🚗 Car Filter<br><b>Recommended</b></div>', unsafe_allow_html=True)

# #         # ================= HEALTH =================
# #         st.markdown("## ❤️ Health Risk")

# #         h1,h2,h3 = st.columns(3)

# #         h1.markdown('<div class="health"><b>Asthma</b><br>Mild risk. Avoid outdoor pollution.</div>', unsafe_allow_html=True)
# #         h2.markdown('<div class="health"><b>Heart</b><br>Moderate risk. Avoid exertion.</div>', unsafe_allow_html=True)
# #         h3.markdown('<div class="health"><b>Allergies</b><br>High sensitivity. Use mask.</div>', unsafe_allow_html=True)

# #         # ================= GRAPH =================
# #         st.markdown("## 📊 Pollutants")

# #         df = pd.DataFrame(sub.items(),columns=["Pollutant","Value"])
# #         st.bar_chart(df.set_index("Pollutant"))

# #         # ================= FORECAST =================
# #         st.markdown("## 🔮 7 Day Forecast")

# #         days = get_days()
# #         vals = forecast(sub)

# #         cols = st.columns(7)

# #         for i in range(7):
# #             label,colr = category(vals[i])

# #             cols[i].markdown(f"""
# #             <div class="forecast">
# #                 <h4>{days[i]}</h4>
# #                 <h2 style="color:{colr}">{vals[i]}</h2>
# #                 <p>{label}</p>
# #             </div>
# #             """, unsafe_allow_html=True)


# import streamlit as st
# import numpy as np
# import pandas as pd
# import joblib
# import requests
# from datetime import datetime, timedelta

# st.set_page_config(page_title="Prediction")

# st.markdown("""
# <style>
#     [data-testid="stSidebarNav"] ul li:first-child {
#         display: none;
#     }
# </style>
# """, unsafe_allow_html=True)

# # ================================
# # CONFIG
# # ================================




# API = "f1a84cec8ce821803f922fc4d119f07ee16d6bd7"

# FEATURES = ["PM2.5","PM10","NO2","SO2","CO","O3"]

# # ================================
# # LOAD MODEL
# # ================================
# @st.cache_resource
# def load():
#     return joblib.load("future_model.pkl"), joblib.load("future_scaler.pkl")

# model, scaler = load()

# # ================================
# # FETCH DATA
# # ================================
# def fetch(city):
#     url = f"https://api.waqi.info/feed/{city}/?token={API}"
#     res = requests.get(url).json()

#     if res["status"] != "ok":
#         return None, None, None

#     iaqi = res["data"]["iaqi"]

#     raw = {
#         "PM2.5": iaqi.get("pm25",{}).get("v"),
#         "PM10": iaqi.get("pm10",{}).get("v"),
#         "NO2": iaqi.get("no2",{}).get("v"),
#         "SO2": iaqi.get("so2",{}).get("v"),
#         "CO": iaqi.get("co",{}).get("v"),
#         "O3": iaqi.get("o3",{}).get("v"),
#     }

#     missing = sum([1 for v in raw.values() if v is None])

#     values = [v for v in raw.values() if v is not None]

#     if len(values) == 0:
#         return None, None, None

#     mean_val = np.mean(values)

#     filled = raw.copy()
#     for k in filled:
#         if filled[k] is None:
#             filled[k] = mean_val

#     return raw, filled, missing

# # ================================
# # LOGIC
# # ================================
# def predict(sub):
#     df = pd.DataFrame([sub])
#     pred = model.predict(scaler.transform(df))[0]
#     return float(max(0, min(pred, 500)))

# def category(aqi):
#     if aqi<=50: return "GOOD","#00e676"
#     elif aqi<=100: return "SATISFACTORY","#aeea00"
#     elif aqi<=200: return "MODERATE","#ffca28"
#     elif aqi<=300: return "POOR","#ff7043"
#     else: return "SEVERE","#ff1744"

# # SMART FORECAST
# def forecast(sub, current_aqi, use_model):
#     preds = []

#     for _ in range(7):
#         base = predict(sub) if use_model else current_aqi
#         variation = np.random.uniform(-10,10)
#         val = max(0, min(base + variation, 500))
#         preds.append(round(val,1))

#     return preds

# def get_days():
#     today = datetime.today()
#     return [(today+timedelta(days=i)).strftime("%a") for i in range(7)]

# # ================================
# # HEALTH (DYNAMIC)
# # ================================
# def health(aqi):
#     if aqi<=50:
#         return ["Safe for asthma","No heart risk","No allergies"]
#     elif aqi<=100:
#         return ["Mild irritation","Low heart stress","Minor allergy"]
#     elif aqi<=200:
#         return ["Breathing discomfort","Avoid exertion","Use mask"]
#     elif aqi<=300:
#         return ["Asthma risk high","Heart strain","High allergy"]
#     else:
#         return ["Severe danger","Heart risk","Stay indoors"]

# # ================================
# # STYLING (UNCHANGED UI)
# # ================================
# st.markdown("""
# <style>
# .stApp { background:white; }

# .big-card {
#     background: linear-gradient(135deg,#1e293b,#312e81);
#     padding: 40px;
#     border-radius: 20px;
#     text-align: center;
#     color: white !important;
# }

# .solution {
#     background: white;
#     padding: 15px;
#     border-radius: 12px;
#     text-align: center;
#     color: #111827;
# }

# .health {
#     background: linear-gradient(135deg,#1e293b,#0f172a);
#     padding: 20px;
#     border-radius: 15px;
#     color: white !important;
# }

# .forecast {
#     background: linear-gradient(135deg,#1e293b,#0f172a);
#     padding: 20px;
#     border-radius: 15px;
#     text-align: center;
#     color: white !important;
# }

# .big-card *, .health *, .forecast * {
#     color: white !important;
# }
# </style>
# """, unsafe_allow_html=True)

# # ================================
# # HEADER
# # ================================
# st.markdown("<h1 style='text-align:center;'>🌫️ AQI MONITOR</h1>", unsafe_allow_html=True)

# # LEFT ALIGNED INPUT
# city = st.text_input("Enter City", placeholder="e.g. Delhi, Mumbai")

# check = st.button("Check AQI")

# # ================================
# # MAIN
# # ================================
# if check:

#     raw, sub, missing = fetch(city)

#     if not raw:
#         st.error("City not found")
#     else:
#         available = [v for v in raw.values() if v is not None]
#         aqi = int(max(available))

#         cat,color = category(aqi)

#         use_model = True
#         if missing >= 2:
#             use_model = False

#         tomorrow = predict(sub) if use_model else aqi
#         vals = forecast(sub, aqi, use_model)

#         # AQI CARD
#         st.markdown(f"""
#         <div class="big-card">
#             <h2>{city.upper()}</h2>
#             <h1 style="font-size:80px;color:{color}">{aqi}</h1>
#             <h4>{cat}</h4>
#             <p>Tomorrow: {round(tomorrow,1)}</p>
#         </div>
#         """, unsafe_allow_html=True)

#         if missing > 0:
#             st.warning("⚠ Missing pollutant data → forecast adjusted near current AQI")

#         # SOLUTIONS
#         st.markdown("## 🛡️ Solutions")

#         s1,s2,s3,s4 = st.columns(4)
#         s1.markdown('<div class="solution">😷 N95 Mask<br><b>Must</b></div>', unsafe_allow_html=True)
#         s2.markdown('<div class="solution">🏠 Stay Indoors<br><b>Must</b></div>', unsafe_allow_html=True)
#         s3.markdown('<div class="solution">🧴 Air Purifier<br><b>Turn On</b></div>', unsafe_allow_html=True)
#         s4.markdown('<div class="solution">🚗 Car Filter<br><b>Recommended</b></div>', unsafe_allow_html=True)

#         # HEALTH
#         st.markdown("## ❤️ Health Risk")

#         advice = health(aqi)
#         h1,h2,h3 = st.columns(3)

#         h1.markdown(f'<div class="health"><b>Asthma</b><br>{advice[0]}</div>', unsafe_allow_html=True)
#         h2.markdown(f'<div class="health"><b>Heart</b><br>{advice[1]}</div>', unsafe_allow_html=True)
#         h3.markdown(f'<div class="health"><b>Allergies</b><br>{advice[2]}</div>', unsafe_allow_html=True)

#         # GRAPH (REAL ONLY)
#         st.markdown("## 📊 Pollutants")

#         df = pd.DataFrame(
#             [(k,v) for k,v in raw.items() if v is not None],
#             columns=["Pollutant","Value"]
#         )
#         st.bar_chart(df.set_index("Pollutant"))

#         # FORECAST
#         st.markdown("## 🔮 7 Day Forecast")

#         days = get_days()
#         cols = st.columns(7)

#         for i in range(7):
#             label,colr = category(vals[i])

#             cols[i].markdown(f"""
#             <div class="forecast">
#                 <h4>{days[i]}</h4>
#                 <h2 style="color:{colr}">{vals[i]}</h2>
#                 <p>{label}</p>
#             </div>
#             """, unsafe_allow_html=True)


import streamlit as st
import numpy as np
import pandas as pd
import joblib
import requests
from datetime import datetime, timedelta

# ================================
# PAGE CONFIG
# ================================
st.set_page_config(page_title="Prediction", layout="wide")

# Hide default "app"
st.markdown("""
<style>
[data-testid="stSidebarNav"] ul li:first-child {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# ================================
# CONFIG
# ================================
API = "f1a84cec8ce821803f922fc4d119f07ee16d6bd7"
FEATURES = ["PM2.5","PM10","NO2","SO2","CO","O3"]

# ================================
# LOAD MODEL
# ================================
@st.cache_resource
def load():
    return joblib.load("future_model.pkl"), joblib.load("future_scaler.pkl")

model, scaler = load()

# ================================
# FETCH DATA
# ================================
def fetch(city):
    url = f"https://api.waqi.info/feed/{city}/?token={API}"
    res = requests.get(url).json()

    if res["status"] != "ok":
        return None, None, None

    iaqi = res["data"]["iaqi"]

    raw = {
        "PM2.5": iaqi.get("pm25",{}).get("v"),
        "PM10": iaqi.get("pm10",{}).get("v"),
        "NO2": iaqi.get("no2",{}).get("v"),
        "SO2": iaqi.get("so2",{}).get("v"),
        "CO": iaqi.get("co",{}).get("v"),
        "O3": iaqi.get("o3",{}).get("v"),
    }

    missing = sum([1 for v in raw.values() if v is None])
    values = [v for v in raw.values() if v is not None]

    if len(values) == 0:
        return None, None, None

    mean_val = np.mean(values)

    filled = raw.copy()
    for k in filled:
        if filled[k] is None:
            filled[k] = mean_val

    return raw, filled, missing

# ================================
# LOGIC
# ================================
def predict(sub):
    df = pd.DataFrame([sub])
    pred = model.predict(scaler.transform(df))[0]
    return float(max(0, min(pred, 500)))

def category(aqi):
    if aqi<=50: return "GOOD","#00e676"
    elif aqi<=100: return "SATISFACTORY","#aeea00"
    elif aqi<=200: return "MODERATE","#ffca28"
    elif aqi<=300: return "POOR","#ff7043"
    else: return "SEVERE","#ff1744"

def forecast(sub, current_aqi, use_model):
    preds = []
    for _ in range(7):
        base = predict(sub) if use_model else current_aqi
        variation = np.random.uniform(-10,10)
        val = max(0, min(base + variation, 500))
        preds.append(round(val,1))
    return preds

def get_days():
    today = datetime.today()
    return [(today+timedelta(days=i)).strftime("%a") for i in range(7)]

def health(aqi):
    if aqi<=50:
        return ["Safe for asthma","No heart risk","No allergies"]
    elif aqi<=100:
        return ["Mild irritation","Low heart stress","Minor allergy"]
    elif aqi<=200:
        return ["Breathing discomfort","Avoid exertion","Use mask"]
    elif aqi<=300:
        return ["Asthma risk high","Heart strain","High allergy"]
    else:
        return ["Severe danger","Heart risk","Stay indoors"]

# ================================
# STYLING
# ================================
st.markdown("""
<style>

.stApp {
    background: white;
}

.big-card {
    background: linear-gradient(135deg,#1e293b,#312e81);
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    color: white !important;
}

.solution {
    background: white;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    color: #111827;
}

.health {
    background: linear-gradient(135deg,#1e293b,#0f172a);
    padding: 20px;
    border-radius: 15px;
    color: white !important;
}

/* ✅ FIXED FORECAST CARD */
.forecast {
    background: linear-gradient(135deg,#1e293b,#0f172a);
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    color: white !important;

    min-height: 200px;

    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;

    box-shadow: 0 10px 25px rgba(0,0,0,0.25);

    margin-bottom: 10px;
}

.big-card *, .health *, .forecast * {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# ================================
# HEADER
# ================================
st.markdown("<h1 style='text-align:center;'>🌫️ AQI MONITOR</h1>", unsafe_allow_html=True)

city = st.text_input("Enter City", placeholder="e.g. Delhi, Mumbai")
check = st.button("Check AQI")

# ================================
# MAIN
# ================================
if check:

    raw, sub, missing = fetch(city)

    if not raw:
        st.error("City not found")
    else:
        available = [v for v in raw.values() if v is not None]
        aqi = int(max(available))

        cat,color = category(aqi)

        use_model = True
        if missing >= 2:
            use_model = False

        tomorrow = predict(sub) if use_model else aqi
        vals = forecast(sub, aqi, use_model)

        # AQI CARD
        st.markdown(f"""
        <div class="big-card">
            <h2>{city.upper()}</h2>
            <h1 style="font-size:80px;color:{color}">{aqi}</h1>
            <h4>{cat}</h4>
            <p>Tomorrow: {round(tomorrow,1)}</p>
        </div>
        """, unsafe_allow_html=True)

        if missing > 0:
            st.warning("⚠ Missing pollutant data → forecast adjusted near current AQI")

        # GRAPH
        st.markdown("## 📊 Pollutants")
        df = pd.DataFrame(
            [(k,v) for k,v in raw.items() if v is not None],
            columns=["Pollutant","Value"]
        )
        st.bar_chart(df.set_index("Pollutant"))

        # ================= FORECAST (FIXED) =================
        st.markdown("## 🔮 7 Day Forecast")

        days = get_days()

        # ROW 1
        cols = st.columns(4, gap="large")
        for i in range(4):
            label,colr = category(vals[i])
            cols[i].markdown(f"""
            <div class="forecast">
                <h4>{days[i]}</h4>
                <h2 style="color:{colr}">{vals[i]}</h2>
                <p>{label}</p>
            </div>
            """, unsafe_allow_html=True)

        # SPACING
        st.markdown("<div style='margin-top:40px'></div>", unsafe_allow_html=True)

        # ROW 2 CENTERED
        col1, col2, col3, col4, col5 = st.columns([1,1,1,1,1])
        cards = [col2, col3, col4]

        for i in range(3):
            label,colr = category(vals[i+4])
            cards[i].markdown(f"""
            <div class="forecast">
                <h4>{days[i+4]}</h4>
                <h2 style="color:{colr}">{vals[i+4]}</h2>
                <p>{label}</p>
            </div>
            """, unsafe_allow_html=True)