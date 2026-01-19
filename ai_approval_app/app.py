import streamlit as st

st.title("AI-Based Leave Approval System")

st.write("Enter leave details below:")

# User inputs
days = st.number_input("Number of leave days", min_value=1, max_value=30)
leave_type = st.selectbox("Leave Type", ["Casual", "Sick", "Earned"])
role = st.selectbox("Employee Role", ["Staff", "Manager"])

# Button
if st.button("Check Approval"):
    if days > 15:
        st.error("❌ Leave Rejected: Too many days")
    else:
        st.success("✅ Leave Approved")