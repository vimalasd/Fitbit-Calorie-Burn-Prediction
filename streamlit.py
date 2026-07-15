import streamlit as st
import pandas as pd
import numpy as np
import joblib

#  PAGE CONFIGURATION

st.set_page_config(
    page_title="Fitbit Fitness Dashboard",
    page_icon="🏋️",
    layout="wide"
)

st.title("🏋️ Fitbit Fitness Dashboard")

st.markdown("""
### Welcome

This dashboard contains two Machine Learning modules.

🔥 **Calories Burned Prediction**

🧩 **Workout Pattern Clustering**

Select a page from the sidebar.
""")

page = st.sidebar.radio(
    "Navigation",
    [
        "🔥 Calories Burned Prediction",
        "🧩 Workout Cluster"
    ]
)


#  CALORIES PREDICTION


if page == "🔥 Calories Burned Prediction":

    st.header("🔥 Calories Burned Prediction")
    st.subheader("👤 User Details")

    #  Load Models 

    model = joblib.load("D:/Fitbit project/data/random_forest.pkl")
    
    col1,col2 = st.columns(2)

    with col1:

        age = st.slider(
            "Age",
            min_value=18,
            max_value=100,
            value=25
            )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
            )

        weight = st.slider(
            "Weight (kg)",
            30.0,
            150.0,
            70.0
            )

        height = st.slider(
            "Height (m)",
            1.20,
            2.20,
            1.70
            )

        
        max_bpm = st.slider(
            "Max BPM PCA — Maximum Heart Rate",
            100,
            220,
            180
            )

        avg_bpm = st.slider(
            "Avg BPM — Average Heart Rate",
            60,
            200,
            130
            )

        resting_bpm = st.slider(
            "Resting BPM — Resting Heart Rate",
            40,
            100,
            70
            )

    with col2:

        session = st.slider(
            "Session Duration (hours)", 
            0.25,
            2.00,
            0.25
            )

        workout = st.selectbox(
            "Workout Type",
            [
                "Cardio",
                "HIIT",
                "Mixed",
                "Strength",
                "Yoga"
                
            ]
            )

        fat = st.slider(
            "Fat  % — Body Fat Percentage",
            5.0,
            50.0,
            20.0
            )

        water = st.slider(
            "Water Intake (liters)",
            1.0,
            6.0,
            3.0
            )

        frequency = st.slider(
            "Workout Frequency",
            1,
            7,
            3
            )

        experience = st.selectbox(
            "Experience Level",
            [0, 1, 2, 3],
            format_func=lambda x:
            ["Beginner", "Novice", "Intermediate", "Advanced"][x]
        )


    # Feature Engineering 

    bmi = weight / (height ** 2)
    

    gender = 1 if gender == "Male" else 0
    workout_mapping = {
            "Cardio": 0,
            "HIIT": 1,
            "Mixed": 2,
            "Strength": 3,
            "Yoga": 4,
            
            }

    workout_encoded = workout_mapping[workout]

    if workout == "Cardio":
            base_met = 7
    elif workout == "HIIT":
            base_met = 9.5
    elif workout == "Strength":
                base_met = 6
    elif workout == "Yoga":
            base_met = 3
    elif workout == "Mixed":
            base_met = 8

    base_met

    hr_intensity = avg_bpm / max_bpm

    effective_met = base_met * hr_intensity

    st.subheader("Calculated Features")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("BMI", round(bmi, 2))
    c2.metric("BASE MET",base_met)
    c3.metric("HR Intensity", round(hr_intensity, 2))
    c4.metric("Effective MET", round(effective_met, 2))
    

    # ---------------- Prediction ---------------- #

    if st.button("Predict Calories"):

        
        input_df = pd.DataFrame([[
            age,
            gender,
            weight,
            height,
            max_bpm,
            avg_bpm,
            resting_bpm,
            session,
            workout_encoded,
            fat,
            water,
            frequency,
            experience,
            bmi,
            base_met,
            hr_intensity,
            effective_met

        ]], columns=[
            "Age",
            "Gender",
            "Weight (kg)",
            "Height (m)",
            "Max_BPM",
            "Avg_BPM",
            "Resting_BPM",
            "Session_Duration (hours)",
            "Workout_Type",
            "Fat_Percentage",
            "Water_Intake (liters)",
            "Workout_Frequency (days/week)",
            "Experience_Level",
            "BMI",
            "Base_MET",
            "HR_Intensity",
            "Effective_MET"
        ])
       
        
    
        st.write(input_df)

        prediction = float(model.predict(input_df)[0])
        

        st.success(
            f"🔥 Predicted Calories Burned : {prediction:.2f} kcal"
        )

        if prediction < 150:
            level = "🟢 Light Workout"
            st.info("💡 Light workout — Consider increasing duration or intensity.")
        elif prediction < 300:
            level = "🟡 Moderate Workout"
            st.info("💡 Moderate workout — Good effort! Keep it consistent.")
        elif prediction < 500:
            level = "🟠 High Intensity Workout"
            st.info("💡 High intensity workout — Excellent performance!")
        else:
            level = "🔴 Elite Workout"
            st.info("💡 Elite level workout — Outstanding effort!")
       

#  WORKOUT PATTERN CLUSTERING


elif page == "🧩 Workout Cluster":

    st.header("🧩 Workout Pattern Clustering")

    st.write(
        "Enter your workout details to discover which workout pattern you belong to."
    )

    #  Load Models 

    kmeans = joblib.load("D:/Fitbit project/data/kmeans.pkl")
    cluster_scaler = joblib.load("D:/Fitbit project/data/cluster_scaler.pkl")
    pca_df = pd.read_csv("D:/Fitbit project/data/pca_data1.csv")
    pca = joblib.load("D:/Fitbit project/data/pca.pkl")

    #  Inputs 

    col1, col2, col3 = st.columns(3)

    with col1:

        age = st.slider("Age",18,60,30)

        gender = st.selectbox(
            "Gender",
            ["Male","Female"],
            
        )

        weight = st.slider(
            "Weight (kg)",
            38.0,
            130.0,
            70.0
        )

        height = st.slider(
            "Height (m)",
            1.45,
            1.90,
            1.70
        )

        
    with col2:

        max_bpm = st.slider(
            "Maximum BPM",
            150,
            210,
            180
        )

        avg_bpm = st.slider(
            "Average BPM",
            100,
            190,
            150
        )

        resting_bpm = st.slider(
            "Resting BPM",
            55,
            85,
            70
        )

        session = st.slider(
              "Session Duration (hours)",
               min_value=0.25,
               max_value=3.0,
               value=1.0,
               step=0.25
            )
        

        fat = st.slider(
            "Fat Percentage",
            8.0,
            40.0,
            22.0
        )

    with col3:

        water = st.slider(
            "Water Intake (liters)",
            1.5,
            6.0,
            3.0
        )

        frequency = st.slider(
            "Workout Frequency",
            1,
            7,
            3
        )


        experience = st.selectbox(
            "Experience Level",
            [0,1,2,3],
            format_func=lambda x:
            ["Beginner","Novice","Intermediate","Advanced"][x]
        )

        
    st.markdown("---")

    st.subheader("Calculated Features")

    gender = 1 if gender == "Male" else 0
    bmi = weight / (height ** 2)

    hr_intensity = avg_bpm / max_bpm

    if hr_intensity >= 0.85:
          base_met = 9.5
    elif hr_intensity >= 0.75:
        base_met = 8
    
    elif hr_intensity >= 0.60:
        base_met = 6
    else:
        base_met = 3

    effective_met = base_met * hr_intensity
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("BMI", round(bmi,2))
    c2.metric("BASE MET",base_met)
    c3.metric("HR Intensity", round(hr_intensity,2))
    c4.metric("Effective MET", round(effective_met,2))

    
    
   #  Prediction
    

    if st.button("Find My Cluster"):

    
        input_data = np.array([[
            age,
            gender,
            weight,
            height,
            max_bpm,
            avg_bpm,
            resting_bpm,
            session,
            fat,
            water,
            frequency,
            experience,
            bmi,
            base_met,
            hr_intensity,
            effective_met

        ]])

        input_scaled = cluster_scaler.transform(input_data)

        
        cluster = kmeans.predict(input_scaled)[0]

        st.success(f"Predicted Cluster : {cluster}")

        # Cluster Meaning

        if cluster == 0:

            st.success("🟢 Cluster 0")

            st.write("""
                    **Workout Pattern**

                    • Moderate workout intensity

                    • Regular exercise

                    • Average heart rate

                    • Moderate calorie burn
                    """)

        elif cluster == 1:

            st.success("🟠 Cluster 1")

            st.write("""
                    **Workout Pattern**

                    • High intensity workout

                    • Long workout duration

                    • High heart rate

                    • Experienced users
                    """)

        else:

            st.success("🔵 Cluster 2")

            st.write("""
                    **Workout Pattern**

                    • Light workout

                    • Short workout duration

                    • Beginner users

                    • Low calorie burn
                    """)

       

        # PCA Visualization

        st.subheader("Workout Pattern Visualization")

        user_point = pca.transform(input_scaled)

        import matplotlib.pyplot as plt
        import seaborn as sns

        fig, ax = plt.subplots(figsize=(9,6))

        sns.scatterplot(
            data=pca_df,
            x="PC1",
            y="PC2",
            hue="Cluster",
            palette="Set2",
            alpha=0.6,
            ax=ax
        )

        ax.scatter(
            user_point[:,0],
            user_point[:,1],
            color="black",
            marker="*",
            s=250,
            label="You"
        )

        ax.legend()

        st.pyplot(fig)
        

        