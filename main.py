import streamlit as st
st.title("Hello, Streamlit!")
st.subheader("This is a simple Streamlit app.")
st.text("You can write text, display data, and create interactive widgets.")
st.write("Here's an example of a DataFrame:")
chai = st.selectbox("Choose a type of tea:", ["Green Tea", "Black Tea", "Oolong Tea"])

st.write(f"You selected: {chai}. Excellent choice!")

st.success("Your tea has been brewed successfully!")