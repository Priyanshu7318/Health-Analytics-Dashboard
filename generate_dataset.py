import pandas as pd
import numpy as np

def generate_health_dataset(num_records=10000):
    # Set random seed for reproducibility
    np.random.seed(42)
    # Generate Patient IDs
    patient_ids = [f'P{i:06d}' for i in range(1, num_records + 1)]
    # Age (18-80)
    age = np.random.randint(18, 81, num_records) 
    # Gender
    gender = np.random.choice(['Male', 'Female', 'Other'], num_records, p=[0.48, 0.48, 0.04])
    # Height (145-200 cm)
    height_cm = np.random.uniform(145, 200, num_records).round(1)
    # Weight (40-130 kg)
    weight_kg = np.random.uniform(40, 130, num_records).round(1)
    # Calculate BMI
    bmi = (weight_kg / (height_cm / 100) ** 2).round(1)
    # Sleep Duration (4-10 hours)
    sleep_duration = np.random.uniform(4, 10, num_records).round(1)
    # Daily Steps (500-25000)
    daily_steps = np.random.randint(500, 25001, num_records)
    # Water Intake (1-6 liters)
    water_intake_l = np.random.uniform(1, 6, num_records).round(1)
    # Exercise Frequency (0-7 days/week)
    exercise_frequency = np.random.randint(0, 8, num_records)
    # Stress Level (1-10)
    stress_level = np.random.randint(1, 11, num_records)
    # Fitness Level (1-10) - correlated with exercise
    fitness_level = np.clip((exercise_frequency * 1.5) + np.random.randint(-2, 3, num_records), 1, 10).astype(int)
    # Heart Rate (55-120 bpm)
    heart_rate = np.random.randint(55, 121, num_records)
    # Calories Burned (1200-4500)
    calories_burned = np.random.randint(1200, 4501, num_records)
    # Smoking Status
    smoking_status = np.random.choice(['Yes', 'No'], num_records, p=[0.2, 0.8])
    # Alcohol Consumption
    alcohol_consumption = np.random.choice(['Never', 'Occasionally', 'Frequently'], num_records, p=[0.4, 0.4, 0.2])
    # Cholesterol Level
    cholesterol = np.random.choice(['Normal', 'Borderline', 'High'], num_records, p=[0.5, 0.3, 0.2])
    # Blood Sugar
    blood_sugar = np.random.choice(['Normal', 'Prediabetes', 'Diabetes'], num_records, p=[0.55, 0.3, 0.15])
    # Calculate Health Score (depends on BMI, sleep, exercise, water, stress)
    bmi_factor = np.where((bmi >= 18.5) & (bmi <= 24.9), 25, 
                          np.where((bmi >= 17) & (bmi <= 29.9), 15, 5))
    sleep_factor = np.where(sleep_duration >= 7, 20, np.where(sleep_duration >= 5, 12, 5))
    exercise_factor = (exercise_frequency * 2)
    water_factor = np.where(water_intake_l >= 3, 15, np.where(water_intake_l >= 2, 8, 3))
    stress_factor = 25 - (stress_level * 2)    
    health_score = np.clip(bmi_factor + sleep_factor + exercise_factor + water_factor + stress_factor, 0, 100).round(1)
    
    # Determine Disease Risk Category
    def calculate_disease_risk(row):
        risk = 0
        if row['Smoking_Status'] == 'Yes':
            risk += 2
        if row['Cholesterol_Level'] == 'High':
            risk += 2
        elif row['Cholesterol_Level'] == 'Borderline':
            risk += 1
        if row['Blood_Sugar'] == 'Diabetes':
            risk += 2
        elif row['Blood_Sugar'] == 'Prediabetes':
            risk += 1
        if row['BMI'] > 30:
            risk += 1
        if row['Health_Score'] < 50:
            risk += 2
        if risk <= 2:
            return 'Low'
        elif risk <= 5:
            return 'Medium'
        else:
            return 'High'
    
    # Determine Health Category
    def calculate_health_category(score):
        if score >= 80:
            return 'Excellent'
        elif score >= 60:
            return 'Good'
        elif score >= 40:
            return 'Average'
        else:
            return 'Poor'
    
    # Create DataFrame
    df = pd.DataFrame({
        'Patient_ID': patient_ids,
        'Age': age,
        'Gender': gender,
        'Height_cm': height_cm,
        'Weight_kg': weight_kg,
        'BMI': bmi,
        'Health_Score': health_score,
        'Sleep_Duration': sleep_duration,
        'Daily_Steps': daily_steps,
        'Water_Intake_L': water_intake_l,
        'Exercise_Frequency': exercise_frequency,
        'Stress_Level': stress_level,
        'Fitness_Level': fitness_level,
        'Heart_Rate': heart_rate,
        'Calories_Burned': calories_burned,
        'Smoking_Status': smoking_status,
        'Alcohol_Consumption': alcohol_consumption,
        'Cholesterol_Level': cholesterol,
        'Blood_Sugar': blood_sugar
    })
    
    df['Disease_Risk'] = df.apply(calculate_disease_risk, axis=1)
    df['Health_Category'] = df['Health_Score'].apply(calculate_health_category)
    
    # Reorder columns
    df = df[[
        'Patient_ID', 'Age', 'Gender', 'Height_cm', 'Weight_kg', 'BMI',
        'Health_Score', 'Sleep_Duration', 'Daily_Steps', 'Water_Intake_L',
        'Exercise_Frequency', 'Stress_Level', 'Fitness_Level', 'Heart_Rate',
        'Calories_Burned', 'Smoking_Status', 'Alcohol_Consumption',
        'Cholesterol_Level', 'Blood_Sugar', 'Disease_Risk', 'Health_Category'
    ]]
    
    return df
if __name__ == "__main__":
    print("Generating health dataset...")
    dataset = generate_health_dataset(10000)
    print("Dataset generated!")
    print(dataset.head())
    print("\nSaving dataset to health_dataset.xlsx...")
    
    # Create dataset directory if it doesn't exist
    import os
    os.makedirs('dataset', exist_ok=True)
    
    dataset.to_excel('dataset/health_dataset.xlsx', index=False)
    print("Dataset saved successfully!")
