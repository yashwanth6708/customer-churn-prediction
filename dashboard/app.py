import streamlit as st
import requests
import pandas as pd

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)
# ==================================================
# PREDICTION HISTORY
# ==================================================

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

# ==================================================
# HEADER
# ==================================================

st.title("📊 Customer Churn Prediction")

st.write(
    "Predict whether a telecom customer is likely to churn "
    "using a Machine Learning model."
)

st.divider()


# ==================================================
# CUSTOMER INFORMATION
# ==================================================

st.header("👤 Customer Information")

col1, col2, col3 = st.columns(3)


with col1:

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    senior_citizen = st.selectbox(
        "Senior Citizen",
        [0, 1]
    )

    partner = st.selectbox(
        "Partner",
        ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Dependents",
        ["Yes", "No"]
    )

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=72,
        value=24
    )


with col2:

    phone_service = st.selectbox(
        "Phone Service",
        ["Yes", "No"]
    )

    multiple_lines = st.selectbox(
        "Multiple Lines",
        [
            "No",
            "Yes",
            "No phone service"
        ]
    )

    internet_service = st.selectbox(
        "Internet Service",
        [
            "DSL",
            "Fiber optic",
            "No"
        ]
    )

    online_security = st.selectbox(
        "Online Security",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    online_backup = st.selectbox(
        "Online Backup",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )


with col3:

    device_protection = st.selectbox(
        "Device Protection",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    tech_support = st.selectbox(
        "Tech Support",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    streaming_tv = st.selectbox(
        "Streaming TV",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )


# ==================================================
# CONTRACT AND PAYMENT
# ==================================================

st.divider()

st.header("💳 Contract & Payment Information")

col1, col2, col3 = st.columns(3)


with col1:

    contract = st.selectbox(
        "Contract",
        [
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )


with col2:

    paperless_billing = st.selectbox(
        "Paperless Billing",
        [
            "Yes",
            "No"
        ]
    )


with col3:

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )


# ==================================================
# BILLING INFORMATION
# ==================================================

st.divider()

st.header("💰 Billing Information")

col1, col2 = st.columns(2)


with col1:

    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        value=70.0,
        step=1.0
    )


with col2:

    total_charges = st.number_input(
        "Total Charges",
        min_value=0.0,
        value=1500.0,
        step=10.0
    )


# ==================================================
# PREDICTION BUTTON
# ==================================================

st.divider()

st.header("🔮 Churn Prediction")

predict_button = st.button(
    "🔮 Predict Customer Churn",
    use_container_width=True
)


# ==================================================
# PREDICTION
# ==================================================

if predict_button:

    # ----------------------------------------------
    # CREATE CUSTOMER DATA
    # ----------------------------------------------

    customer_data = {

        "gender": gender,

        "SeniorCitizen": senior_citizen,

        "Partner": partner,

        "Dependents": dependents,

        "tenure": tenure,

        "PhoneService": phone_service,

        "MultipleLines": multiple_lines,

        "InternetService": internet_service,

        "OnlineSecurity": online_security,

        "OnlineBackup": online_backup,

        "DeviceProtection": device_protection,

        "TechSupport": tech_support,

        "StreamingTV": streaming_tv,

        "StreamingMovies": streaming_movies,

        "Contract": contract,

        "PaperlessBilling": paperless_billing,

        "PaymentMethod": payment_method,

        "MonthlyCharges": monthly_charges,

        "TotalCharges": total_charges
    }


    # ----------------------------------------------
    # SEND DATA TO FASTAPI
    # ----------------------------------------------

    try:

        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=customer_data,
            timeout=10
        )


        # ------------------------------------------
        # SUCCESS
        # ------------------------------------------

        if response.status_code == 200:

            result = response.json()

            probability = result["churn_probability"]

            prediction = result["prediction"]

            risk = result["risk_level"]
            st.session_state.prediction_history.append({
                 "Churn Probability": f"{probability * 100:.2f}%",
                 "Prediction": prediction,
                 "Risk Level": risk
            })

            st.success(
                "✅ Prediction completed successfully!"
            )


            # --------------------------------------
            # PREDICTION RESULT
            # --------------------------------------

            st.subheader("📊 Prediction Result")

            col1, col2, col3 = st.columns(3)


            with col1:

                st.metric(
                    "Churn Probability",
                    f"{probability * 100:.2f}%"
                )


            with col2:

                st.metric(
                    "Prediction",
                    prediction
                )


            with col3:

                st.metric(
                    "Risk Level",
                    risk
                )


            # --------------------------------------
            # PROBABILITY
            # --------------------------------------

            st.subheader("📈 Churn Probability")


            col1, col2 = st.columns(2)


            with col1:

                st.metric(
                    "No Churn Probability",
                    f"{(1 - probability) * 100:.2f}%"
                )


            with col2:

                st.metric(
                    "Churn Probability",
                    f"{probability * 100:.2f}%"
                )


            # --------------------------------------
            # PROGRESS BAR
            # --------------------------------------

            st.progress(
                probability
            )


            # --------------------------------------
            # RISK MESSAGE
            # --------------------------------------

            if risk == "Low":

                st.info(
                    "🟢 Low Risk: This customer has a "
                    "relatively low probability of churning."
                )


            elif risk == "Medium":

                st.warning(
                    "🟡 Medium Risk: This customer may "
                    "require additional attention to reduce churn."
                )


            else:

                st.error(
                    "🔴 High Risk: This customer has a "
                    "high probability of churning."
                )


            # --------------------------------------
            # RECOMMENDED ACTION
            # --------------------------------------

            st.subheader("💡 Recommended Action")


            if risk == "Low":

                st.write(
                    "Continue regular customer engagement "
                    "and maintain the current service experience."
                )


            elif risk == "Medium":

                st.write(
                    "Consider targeted offers, service improvements, "
                    "or customer support to reduce the possibility "
                    "of churn."
                )


            else:

                st.write(
                    "Consider immediate retention strategies such "
                    "as personalized offers, discounts, contract "
                    "incentives, or proactive customer support."
                )


        # ------------------------------------------
        # API ERROR
        # ------------------------------------------

        else:

            st.error(
                f"❌ API returned an error: "
                f"{response.status_code}"
            )


    # ----------------------------------------------
    # CONNECTION ERROR
    # ----------------------------------------------

    except requests.exceptions.ConnectionError:

        st.error(
            "❌ Cannot connect to FastAPI. "
            "Make sure Uvicorn is running on port 8000."
        )


    # ----------------------------------------------
    # TIMEOUT ERROR
    # ----------------------------------------------

    except requests.exceptions.Timeout:

        st.error(
            "❌ The API request timed out."
        )


    # ----------------------------------------------
    # OTHER ERROR
    # ----------------------------------------------

    except Exception as e:

        st.error(
            f"❌ Unexpected error: {e}"
        )

# ==================================================
# PREDICTION HISTORY
# ==================================================

st.divider()

st.header("📋 Prediction History")

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    history_df.index = history_df.index + 1

    history_df.index.name = "Prediction"

    st.dataframe(
        history_df,
        use_container_width=True
    )

    if st.button("🗑️ Clear Prediction History"):

        st.session_state.prediction_history = []

        st.rerun()

else:

    st.info(
        "No predictions have been made yet."
    )
# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "Customer Churn Prediction System | "
    "Machine Learning + FastAPI + Streamlit"
)