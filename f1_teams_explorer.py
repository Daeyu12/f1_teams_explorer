
import streamlit as st

# Page config
st.set_page_config(page_title="F1 Teams Explorer", page_icon="🏎️", layout="wide")

st.title("🏎️ Formula 1 Teams Explorer")

# Team data
teams = {
    "Red Bull Racing": {
        "Team Principal": "Christian Horner",
        "Drivers": ["Max Verstappen", "Sergio Pérez"],
        "Past Drivers": ["Daniel Ricciardo", "Sebastian Vettel", "Pierre Gasly"],
        "Other Members": ["Adrian Newey (Chief Technical Officer)"]
    },
    "Mercedes": {
        "Team Principal": "Toto Wolff",
        "Drivers": ["Lewis Hamilton", "George Russell"],
        "Past Drivers": ["Nico Rosberg", "Valtteri Bottas"],
        "Other Members": ["James Allison (Technical Director)"]
    },
    "Ferrari": {
        "Team Principal": "Frédéric Vasseur",
        "Drivers": ["Charles Leclerc", "Carlos Sainz"],
        "Past Drivers": ["Sebastian Vettel", "Fernando Alonso", "Kimi Räikkönen"],
        "Other Members": ["Enrico Cardile (Chassis Technical Director)"]
    },
    "McLaren": {
        "Team Principal": "Andrea Stella",
        "Drivers": ["Lando Norris", "Oscar Piastri"],
        "Past Drivers": ["Lewis Hamilton", "Jenson Button", "Fernando Alonso"],
        "Other Members": ["Zak Brown (CEO)"]
    },
    "Aston Martin": {
        "Team Principal": "Mike Krack",
        "Drivers": ["Fernando Alonso", "Lance Stroll"],
        "Past Drivers": ["Sebastian Vettel", "Sergio Pérez"],
        "Other Members": ["Dan Fallows (Technical Director)"]
    },
    "Alpine": {
        "Team Principal": "Bruno Famin",
        "Drivers": ["Esteban Ocon", "Pierre Gasly"],
        "Past Drivers": ["Fernando Alonso", "Daniel Ricciardo"],
        "Other Members": ["Pat Fry (Technical Director)"]
    }
}

# Sidebar for team selection
st.sidebar.header("Select a Team")
team_choice = st.sidebar.selectbox("Choose your team:", list(teams.keys()))

# Display team info
team = teams[team_choice]

st.header(f"🏁 {team_choice}")

col1, col2 = st.columns(2)

with col1:
    st.subheader("👨‍✈️ Current Drivers")
    for driver in team["Drivers"]:
        st.write(f"- {driver}")

    st.subheader("🏎️ Past Drivers")
    for driver in team["Past Drivers"]:
        st.write(f"- {driver}")

with col2:
    st.subheader("👔 Team Principal")
    st.write(team["Team Principal"])

    st.subheader("🛠️ Key Team Members")
    for member in team["Other Members"]:
        st.write(f"- {member}")

# Optional extra info
st.markdown("---")
st.info("Click different teams from the sidebar to explore their details!")
