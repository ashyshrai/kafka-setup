import sqlite3
import pandas as pd
import streamlit as st
import pydeck as pdk

# Connect to DB
DB_PATH = "../db/garmin.db"   # adjust path if needed
conn = sqlite3.connect(DB_PATH)

st.title("📍 User Path Tracker")

# --- Load users ---
users_df = pd.read_sql_query("SELECT DISTINCT user_id FROM coordinates", conn)
if users_df.empty:
    st.warning("No users found in database.")
else:
    user_id = st.selectbox("Select a user", users_df["user_id"].tolist())

    # --- Load coordinates for selected user ---
    coords_df = pd.read_sql_query(
        f"""
        SELECT lat, lon, timestamp
        FROM coordinates
        WHERE user_id = '{user_id}'
        ORDER BY timestamp ASC
        """,
        conn
    )

    if coords_df.empty:
        st.info("No coordinates yet for this user.")
    else:
        # Show last updated time
        last_update = coords_df["timestamp"].max()
        st.metric("Last Updated", last_update)

        # --- Prepare data for Pydeck ---
        coords_df["coordinates"] = coords_df[["lon", "lat"]].values.tolist()

        # Path Layer (connect dots by timestamp)
        path_layer = pdk.Layer(
            "PathLayer",
            data=[{"path": coords_df["coordinates"].tolist(), "name": "user_path"}],
            get_path="path",
            get_color=[255, 0, 0],
            width_scale=2,
            width_min_pixels=2,
        )

        # Scatter Layer (smaller circles)
        scatter_layer = pdk.Layer(
            "ScatterplotLayer",
            data=coords_df,
            get_position="coordinates",
            get_color=[0, 0, 255],
            get_radius=20,   # smaller circles (default is ~1000!)
        )

        # Viewport
        view_state = pdk.ViewState(
            latitude=coords_df["lat"].mean(),
            longitude=coords_df["lon"].mean(),
            zoom=12,
            pitch=0,
        )

        # Combine layers
        st.pydeck_chart(pdk.Deck(layers=[path_layer, scatter_layer], initial_view_state=view_state))

        # Show raw data
        with st.expander("Raw data"):
            st.write(coords_df)

conn.close()
