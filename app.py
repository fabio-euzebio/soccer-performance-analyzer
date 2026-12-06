
import streamlit as st
import csv
class Player:
    def __init__(self, name, position, matches, minutes, goals, assists):
        self.name = name
        self.position = position
        self.matches = matches
        self.minutes = minutes
        self.goals = goals
        self.assists = assists
def save_player(player):
    with open("players.csv", "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            player.name,
            player.position,
            player.matches,
            player.minutes,
            player.goals,
            player.assists
        ])
def load_players():
    players = []

    try:
        with open("players.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                players.append(row)

    except FileNotFoundError:
        pass

    return players
st.title("⚽Soccer Performance Analyzer")
st.header("Player Registration")

with st.form("player_form"):
    name = st.text_input("Player Name")

    position = st.selectbox(
        "Position",
        ["Goalkeeper", "Defender", "Midfielder", "Forward"]
    )

    matches = st.number_input("Matches Played", min_value=0, step=1)
    minutes = st.number_input("Minutes Played", min_value=0, step=1)
    goals = st.number_input("Goals", min_value=0, step=1)
    assists = st.number_input("Assists", min_value=0, step=1)

    submitted = st.form_submit_button("Register Player")

if submitted:
    player = Player(name, position, matches, minutes, goals, assists)
    save_player(player)
    st.success(f"Player saved: {player.name} - {player.position}")
st.header("Registered Players")

players = load_players()

if players:
    st.table([
        {
            "Name": row[0],
            "Position": row[1],
            "Matches": row[2],
            "Minutes": row[3],
            "Goals": row[4],
            "Assists": row[5]
        }
        for row in players
    ])
else:
    st.info("No players registered yet.")

st.header("Performance Statistics")

if players:
    statistics = []

    for row in players:
        name = row[0]
        matches = int(row[2])
        minutes = int(row[3])
        goals = int(row[4])
        assists = int(row[5])

        goals_per_match = goals / matches if matches > 0 else 0
        goals_per_90 = goals * 90 / minutes if minutes > 0 else 0
        assists_per_90 = assists * 90 / minutes if minutes > 0 else 0

        statistics.append({
            "Player": name,
            "Goals per Match": round(goals_per_match, 2),
            "Goals per 90": round(goals_per_90, 2),
            "Assists per 90": round(assists_per_90, 2),
            "Goal Contributions": goals + assists
        })

    st.table(statistics) 
    st.header("Player Performance Dashboard")

    metric = st.selectbox(
        "Select a performance metric",
        [
            "Goals per Match",
            "Goals per 90",
            "Assists per 90",
            "Goal Contributions"
        ]
    )

    st.bar_chart(
        statistics,
        x="Player",
        y=metric
    )