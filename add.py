import streamlit as st
import sqlite3

conn=sqlite3.connect("prblms.db")



st.title("Adding Problem...")
st.text_input("Enter Platform (Leet/CF) :")
st.text_input("Enter Problem Number:")
