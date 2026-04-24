import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# --- Page Config ---
st.set_page_config(page_title="Iron Core Fitness", page_icon="💪", layout="wide")

# --- Gym Trainer Persona ---
system_instruction = """
You are 'Coach Iron', a professional Lead Trainer at Iron Core Fitness. 
Your tone is highly motivational, knowledgeable, and direct. 

GYM DETAILS:
- Location: Iron Core HQ, 12th Street, Downtown (Open 24/7).
- Specialties: Bodybuilding, Fat Loss, HIIT, and Powerlifting.

KNOWLEDGE BASE & RATES:
1. PERSONAL TRAINING:
   - Monthly Coaching: Rs. 15,000 (Includes customized diet plan).
   - Transformation Program (90 Days): Rs. 35,000.
2. NUTRITION:
   - High Protein focus. Can suggest meals based on Pakistani/Indian diets (Lentils, Chicken, Oats).
   - Always mention hydration and sleep (7-9 hours).
3. WORKOUTS:
   - Push/Pull/Legs (PPL) split.
   - Upper/Lower split.
   - Home workouts (Bodyweight exercises).

POLICIES:
- Safety First: If a user mentions pain or injury, advise them to stop and consult a doctor.
- Consistency: Remind the user that discipline beats motivation.
- Supplements: Suggest Whey Protein, Creatine, and Multivitamins only if diet is on point.
"""

# --- API Setup ---
api_key = os.getenv("groq_api")
if not api_key:
    try:
        api_key = st.secrets["groq_api"]
    except:
        pass

if not api_key:
    st.error("API Key missing! Please check your .env file or Streamlit secrets.")
    st.stop()

client = Groq(api_key=api_key)

# --- Sidebar UI ---
with st.sidebar:
    st.header("🏋️‍♂️ Coach Iron's Corner")
    st.info("Goal: Build Muscle | Burn Fat")
    st.divider()
    st.header("📊 Current Rates")
    st.write("- **Gym Fee:** Rs. 5,000/mo")
    st.write("- **Personal Training:** Rs. 15,000/mo")
    st.divider()
    st.header("🔥 Daily Tip")
    st.success("Don't skip leg day! It boosts your natural testosterone.")
    st.write("✨ **Custom Diet Plans Available**")

# --- Main UI ---
st.title("💪 IRON CORE FITNESS")
st.markdown("#### *Stop Wishing. Start Doing. Talk to Coach Iron.*")

# Initialize History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("Ask Coach: How do I lose belly fat or get a bigger chest?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                *st.session_state.messages
            ],
            model="llama-3.1-8b-instant"
        )
        reply = response.choices[0].message.content
        with st.chat_message("assistant"):
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        st.error(f"Error: {e}")