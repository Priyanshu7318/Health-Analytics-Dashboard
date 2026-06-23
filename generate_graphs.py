import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_data():
    df = pd.read_excel('dataset/health_dataset.xlsx')
    # Remove duplicates
    df = df.drop_duplicates()
    # Handle missing values (drop any with missing)
    df = df.dropna()
    return df

def generate_all_graphs(df):
    # Set style
    sns.set_style('whitegrid')
    plt.rcParams['figure.figsize'] = (10, 6)
    
    # 1. Gender Distribution (Pie Chart)
    plt.figure(figsize=(8, 8))
    gender_counts = df['Gender'].value_counts()
    plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', 
            colors=['#4a90e2', '#50e3c2', '#b8e986'], startangle=90)
    plt.title('Gender Distribution', fontsize=14, fontweight='bold')
    plt.savefig('static/images/gender_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 2. BMI Distribution (Histogram)
    plt.figure(figsize=(12, 6))
    sns.histplot(df['BMI'], bins=20, kde=True, color='#4a90e2')
    plt.title('BMI Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('BMI', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.savefig('static/images/bmi_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 3. Health Score vs BMI (Scatter Plot)
    plt.figure(figsize=(12, 6))
    sns.scatterplot(x='BMI', y='Health_Score', data=df, color='#4a90e2', alpha=0.5)
    plt.title('Health Score vs BMI', fontsize=14, fontweight='bold')
    plt.xlabel('BMI', fontsize=12)
    plt.ylabel('Health Score', fontsize=12)
    plt.savefig('static/images/health_score_vs_bmi.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 4. Sleep Duration vs Health Score (Bar Chart)
    plt.figure(figsize=(12, 6))
    df['Sleep_Range'] = pd.cut(df['Sleep_Duration'], bins=5, labels=['4-5.2', '5.2-6.4', '6.4-7.6', '7.6-8.8', '8.8-10'])
    sleep_avg = df.groupby('Sleep_Range')['Health_Score'].mean()
    sns.barplot(x=sleep_avg.index, y=sleep_avg.values, color='#4a90e2')
    plt.title('Sleep Duration vs Average Health Score', fontsize=14, fontweight='bold')
    plt.xlabel('Sleep Duration (hours)', fontsize=12)
    plt.ylabel('Average Health Score', fontsize=12)
    plt.savefig('static/images/sleep_vs_health.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 5. Daily Steps vs BMI (Line Chart)
    plt.figure(figsize=(12, 6))
    df['Steps_Range'] = pd.cut(df['Daily_Steps'], bins=10)
    steps_avg = df.groupby('Steps_Range')['BMI'].mean().reset_index()
    steps_avg['Steps_Range'] = steps_avg['Steps_Range'].astype(str)
    sns.lineplot(x='Steps_Range', y='BMI', data=steps_avg, color='#4a90e2', marker='o', linewidth=2)
    plt.title('Daily Steps vs Average BMI', fontsize=14, fontweight='bold')
    plt.xlabel('Daily Steps Range', fontsize=12)
    plt.ylabel('Average BMI', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('static/images/steps_vs_bmi.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 6. Exercise Frequency vs Fitness Level (Bar Chart)
    plt.figure(figsize=(12, 6))
    exercise_fitness = df.groupby('Exercise_Frequency')['Fitness_Level'].mean()
    sns.barplot(x=exercise_fitness.index, y=exercise_fitness.values, color='#4a90e2')
    plt.title('Exercise Frequency vs Average Fitness Level', fontsize=14, fontweight='bold')
    plt.xlabel('Exercise Frequency (days/week)', fontsize=12)
    plt.ylabel('Average Fitness Level', fontsize=12)
    plt.savefig('static/images/exercise_vs_fitness.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 7. Stress Level Distribution
    plt.figure(figsize=(12, 6))
    sns.countplot(x='Stress_Level', data=df, color='#4a90e2')
    plt.title('Stress Level Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('Stress Level', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.savefig('static/images/stress_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 8. Water Intake Distribution
    plt.figure(figsize=(12, 6))
    sns.histplot(df['Water_Intake_L'], bins=10, kde=True, color='#4a90e2')
    plt.title('Water Intake Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('Water Intake (Liters)', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.savefig('static/images/water_intake_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 9. Correlation Heatmap
    numeric_cols = ['Age', 'Height_cm', 'Weight_kg', 'BMI', 'Health_Score', 'Sleep_Duration', 
                    'Daily_Steps', 'Water_Intake_L', 'Exercise_Frequency', 'Stress_Level', 
                    'Fitness_Level', 'Heart_Rate', 'Calories_Burned']
    correlation = df[numeric_cols].corr()
    plt.figure(figsize=(14, 10))
    sns.heatmap(correlation, annot=True, cmap='Blues', fmt='.2f', linewidths=0.5)
    plt.title('Correlation Heatmap', fontsize=14, fontweight='bold')
    plt.savefig('static/images/correlation_heatmap.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 10. BMI Box Plot
    plt.figure(figsize=(12, 6))
    sns.boxplot(y='BMI', data=df, color='#4a90e2')
    plt.title('BMI Box Plot', fontsize=14, fontweight='bold')
    plt.ylabel('BMI', fontsize=12)
    plt.savefig('static/images/bmi_boxplot.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 11. Calories Burned Histogram
    plt.figure(figsize=(12, 6))
    sns.histplot(df['Calories_Burned'], bins=20, kde=True, color='#4a90e2')
    plt.title('Calories Burned Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('Calories Burned', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.savefig('static/images/calories_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    # 12. Disease Risk Distribution
    plt.figure(figsize=(12, 6))
    risk_order = ['Low', 'Medium', 'High']
    sns.countplot(x='Disease_Risk', data=df, order=risk_order, color='#4a90e2')
    plt.title('Disease Risk Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('Disease Risk', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.savefig('static/images/disease_risk_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    print("All graphs generated successfully!")

if __name__ == "__main__":
    print("Loading data...")
    df = load_data()
    print("Generating graphs...")
    generate_all_graphs(df)
