import os

from flask import Flask, render_template, request
import pandas as pd
import numpy as np

app = Flask(__name__)

def load_and_preprocess_data():
    dataset_path = os.path.join(app.root_path, 'dataset', 'health_dataset.xlsx')
    df = pd.read_excel(dataset_path)
    # Remove duplicates
    df = df.drop_duplicates()
    # Handle missing values
    df = df.dropna()
    # Normalize string columns for consistent filtering
    string_columns = df.select_dtypes(include=['object']).columns
    df[string_columns] = df[string_columns].apply(lambda x: x.str.strip())
    return df

def calculate_summary_stats(df):
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    summary = {
        'mean': df[numeric_cols].mean().to_dict(),
        'median': df[numeric_cols].median().to_dict(),
        'mode': df[numeric_cols].mode().iloc[0].to_dict(),
        'max': df[numeric_cols].max().to_dict(),
        'min': df[numeric_cols].min().to_dict(),
        'std': df[numeric_cols].std().to_dict(),
        'var': df[numeric_cols].var().to_dict(),
        'describe': df[numeric_cols].describe().to_dict()
    }
    return summary

def calculate_kpis(df):
    kpis = {
        'total_patients': len(df),
        'avg_bmi': round(df['BMI'].mean(), 1),
        'avg_health_score': round(df['Health_Score'].mean(), 1),
        'avg_sleep_duration': round(df['Sleep_Duration'].mean(), 1),
        'avg_daily_steps': round(df['Daily_Steps'].mean()),
        'avg_water_intake': round(df['Water_Intake_L'].mean(), 1),
        'avg_fitness_level': round(df['Fitness_Level'].mean(), 1),
        'avg_stress_level': round(df['Stress_Level'].mean(), 1)
    }
    return kpis

@app.route('/')
def index():
    # Load data
    df = load_and_preprocess_data()
    
    # Get filters from request
    gender_filter = request.args.get('gender', '')
    age_min = request.args.get('age_min', '')
    age_max = request.args.get('age_max', '')
    health_category_filter = request.args.get('health_category', '')
    disease_risk_filter = request.args.get('disease_risk', '')
    smoking_status_filter = request.args.get('smoking_status', '')
    stress_min = request.args.get('stress_min', '')
    stress_max = request.args.get('stress_max', '')
    bmi_min = request.args.get('bmi_min', '')
    bmi_max = request.args.get('bmi_max', '')
    
    # Apply filters
    filtered_df = df.copy()
    
    if gender_filter:
        filtered_df = filtered_df[filtered_df['Gender'] == gender_filter]
    if age_min:
        filtered_df = filtered_df[filtered_df['Age'] >= int(age_min)]
    if age_max:
        filtered_df = filtered_df[filtered_df['Age'] <= int(age_max)]
    if health_category_filter:
        filtered_df = filtered_df[filtered_df['Health_Category'] == health_category_filter]
    if disease_risk_filter:
        filtered_df = filtered_df[filtered_df['Disease_Risk'] == disease_risk_filter]
    if smoking_status_filter:
        filtered_df = filtered_df[filtered_df['Smoking_Status'] == smoking_status_filter]
    if stress_min:
        filtered_df = filtered_df[filtered_df['Stress_Level'] >= int(stress_min)]
    if stress_max:
        filtered_df = filtered_df[filtered_df['Stress_Level'] <= int(stress_max)]
    if bmi_min:
        filtered_df = filtered_df[filtered_df['BMI'] >= float(bmi_min)]
    if bmi_max:
        filtered_df = filtered_df[filtered_df['BMI'] <= float(bmi_max)]
    
    # Calculate KPIs and summary stats
    kpis = calculate_kpis(filtered_df)
    summary_stats = calculate_summary_stats(filtered_df)
    
    # Get top 20 records
    top_records = filtered_df.head(20).to_dict('records')
    
    # Get unique values for filters
    genders = df['Gender'].unique()
    health_categories = df['Health_Category'].unique()
    disease_risks = df['Disease_Risk'].unique()
    smoking_statuses = df['Smoking_Status'].unique()
    
    return render_template('index.html',
                           kpis=kpis,
                           summary_stats=summary_stats,
                           top_records=top_records,
                           genders=genders,
                           health_categories=health_categories,
                           disease_risks=disease_risks,
                           smoking_statuses=smoking_statuses,
                           filters={
                               'gender': gender_filter,
                               'age_min': age_min,
                               'age_max': age_max,
                               'health_category': health_category_filter,
                               'disease_risk': disease_risk_filter,
                               'smoking_status': smoking_status_filter,
                               'stress_min': stress_min,
                               'stress_max': stress_max,
                               'bmi_min': bmi_min,
                               'bmi_max': bmi_max
                           })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
