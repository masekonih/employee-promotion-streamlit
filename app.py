import streamlit as st
import pandas as pd
import joblib
import pickle

# Load Model
loaded_model = joblib.load("model_logreg.pkl")

categorical_columns = [
    "department",
    "region",
    "education",
    "gender",
    "recruitment_channel"
]

# Page Configuration
st.set_page_config(
    page_title="Employee Promotion Prediction",
    page_icon="📈",
    layout="wide"
)

# Sidebar
st.sidebar.title("📚 Human Capital Promotion")
st.sidebar.info(
    """
This application predicts whether an employee is likely to be promoted based on several employee characteristics using a Logistic Regression model.
"""
)
st.sidebar.success("Model : Logistic Regression")

# Header
st.title("📈 Employee Promotion Prediction")
st.markdown(
    """
Predict employee promotion opportunities using Machine Learning.

Fill in the employee information below and click **Predict Promotion**.
"""
)

# =========================
# Input Form
# =========================
with st.expander("📝 Employee Information", expanded=True):

    col1, col2 = st.columns(2)

    with col1:
        department = st.selectbox(
            "Department",
            [
                "Sales & Marketing",
                "Operations",
                "Technology",
                "Analytics",
                "Finance",
                "HR",
                "Procurement",
                "Legal",
                "R&D"
            ]
        )

        education = st.selectbox(
            "Education",
            [
                "Bachelor's",
                "Master's & above",
                "Below Secondary"
            ]
        )

        gender_labels = {"m": "Male", "f": "Female"}
        gender = st.radio(
            "Gender",
            options=["m", "f"],
            format_func=lambda x: gender_labels[x],
            horizontal=True
        )

        recruitment_labels = {
            "sourcing": "Sourcing",
            "referred": "Referred",
            "other": "Other"
        }
        recruitment_channel = st.selectbox(
            "Recruitment Channel",
            options=["sourcing", "referred", "other"],
            format_func=lambda x: recruitment_labels[x]
        )

        region_options = [f"region_{i}" for i in range(1, 35)]
        region = st.selectbox(
            "Region",
            options=region_options,
            index=6,  # Default: region_7
            format_func=lambda x: x.replace("_", " ").title()
        )

    with col2:
        age = st.slider(
            "Age",
            18,
            60,
            35
        )

        previous_year_rating = st.slider(
            "Previous Year Rating",
            1.0,
            5.0,
            5.0,
            1.0
        )

        no_of_trainings = st.slider(
            "Number of Trainings",
            1,
            10,
            1
        )

        length_of_service = st.slider(
            "Length of Service (Years)",
            1,
            40,
            8
        )

        avg_training_score = st.slider(
            "Average Training Score",
            0,
            100,
            85
        )

        awards_won = st.toggle("Awards Won")

# =========================
# Prediction Button
# =========================
if st.button("🚀 Predict Promotion", use_container_width=True):

    data = pd.DataFrame({
        "department": [department],
        "region": [region],
        "education": [education],
        "gender": [gender],
        "recruitment_channel": [recruitment_channel],
        "no_of_trainings": [no_of_trainings],
        "age": [age],
        "previous_year_rating": [previous_year_rating],
        "length_of_service": [length_of_service],
        "awards_won": [1 if awards_won else 0],
        "avg_training_score": [avg_training_score]
    })

    # Label Encoding
    for col in categorical_columns:
        encoder = pickle.load(open(f"label_encoder_{col}.pkl", "rb"))
        data[col] = encoder.transform(data[col])

    # Prediction
    with st.spinner("Predicting..."):
        prediction = loaded_model.predict(data)[0]
        probability = loaded_model.predict_proba(data)[0][1]

    st.divider()
    st.subheader("📊 Prediction Result")

    c1, c2 = st.columns([1, 1])

    with c1:
        if prediction == 1:
            st.success("🎉 Employee is predicted to be PROMOTED")
            st.balloons()
        else:
            st.error("❌ Employee is predicted NOT to be promoted")

        st.metric(
            label="Promotion Probability",
            value=f"{probability:.2%}"
        )

        st.progress(float(probability))

    with c2:
        st.markdown("### 📋 Employee Summary")

        st.dataframe(
            pd.DataFrame({
                "Feature": [
                    "Department",
                    "Region",
                    "Education",
                    "Gender",
                    "Recruitment",
                    "Trainings",
                    "Age",
                    "Previous Rating",
                    "Length of Service",
                    "Awards Won",
                    "Training Score"
                ],
                "Value": [
                    department,
                    region.replace("_", " ").title(),
                    education,
                    gender_labels[gender],
                    recruitment_labels[recruitment_channel],
                    no_of_trainings,
                    age,
                    previous_year_rating,
                    length_of_service,
                    "Yes" if awards_won else "No",
                    avg_training_score
                ]
            }),
            hide_index=True,
            use_container_width=True
        )

st.markdown("---")
st.caption("Developed using Streamlit | Logistic Regression | Human Capital Promotion Prediction")
