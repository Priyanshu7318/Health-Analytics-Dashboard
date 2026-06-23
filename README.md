# Health Analytics Dashboard

A comprehensive health analytics dashboard built with Python, Flask, Pandas, and Matplotlib.

## Project Structure

```
HealthDashboard/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies
├── generate_dataset.py     # Script to generate health dataset
├── generate_graphs.py      # Script to generate visualizations
├── dataset/
│   └── health_dataset.xlsx # Generated health data
├── templates/
│   └── index.html          # Main dashboard template
└── static/
    ├── css/
    │   └── style.css       # Dashboard styling
    └── images/             # Generated graphs
```

## Features

### 1. Dataset Generation
- 10,000 realistic patient records
- 21 health-related attributes
- Realistic relationships between variables

### 2. Data Analysis
- Duplicate removal
- Missing value handling
- Summary statistics (mean, median, mode, std, var)
- Correlation analysis

### 3. KPI Cards
- Total Patients
- Average BMI
- Average Health Score
- Average Sleep Duration
- Average Daily Steps
- Average Water Intake
- Average Fitness Level
- Average Stress Level

### 4. Visualizations
- Gender Distribution (Pie Chart)
- BMI Distribution (Histogram)
- Health Score vs BMI (Scatter Plot)
- Sleep Duration vs Health Score (Bar Chart)
- Daily Steps vs BMI (Line Chart)
- Exercise Frequency vs Fitness Level (Bar Chart)
- Stress Level Distribution
- Water Intake Distribution
- Correlation Heatmap
- BMI Box Plot
- Calories Burned Histogram
- Disease Risk Distribution

### 5. Filters
- Gender
- Age Range
- Health Category
- Disease Risk
- Smoking Status
- Stress Level Range
- BMI Range

## Installation & Setup

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Generate the dataset:
   ```bash
   python generate_dataset.py
   ```

4. Generate the graphs:
   ```bash
   python generate_graphs.py
   ```

5. Run the Flask app:
   ```bash
   python app.py
   ```

6. Open your browser and go to: `http://localhost:5000`

## Technologies Used

- **Backend**: Python, Flask
- **Data Analysis**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Frontend**: HTML5, CSS3


PORT=5001 python3 app.py


Data Cleaning:

• Age: 18–80
• Height: 145–200 cm
• Weight: 40–130 kg
• BMI should be calculated from height and weight.
• Health Score should depend on BMI, sleep, exercise, water intake, and stress.
• Sleep Duration: 4–10 hours.
• Daily Steps: 500–25000.
• Water Intake: 1–6 liters.
• Exercise Frequency: 0–7 days/week.
• Stress Level: 1–10.
• Fitness Level: 1–10.
• Heart Rate: 55–120 bpm.
• Calories Burned: 1200–4500.
• Smoking Status: Yes/No.
• Alcohol Consumption:

    Never
    Occasionally
    Frequently
• Cholesterol:

    Normal
    Borderline
    High

• Blood Sugar:
    Normal
    Prediabetes
    Diabetes

Disease Risk:

Low
Medium
High

Health Category:

Excellent
Good
Average
Poor


Perform:

Remove duplicates
Handle missing values
Summary statistics
Mean
Median
Mode
Maximum
Minimum
Standard Deviation
Variance
Correlation
Describe()

KPI CARDS:
Display:
Total Patients
Average BMI
Average Health Score
Average Sleep Duration
Average Daily Steps
Average Water Intake
Average Fitness Level
Average Stress Level

GRAPHS:


1. Gender Distribution (Pie Chart)
2. BMI Distribution (Histogram)
3. Health Score vs BMI (Scatter Plot)
4. Sleep Duration vs Health Score (Bar Chart)
5. Daily Steps vs BMI (Line Chart)
6. Exercise Frequency vs Fitness Level (Bar Chart)
7. Stress Level Distribution
8. Water Intake Distribution
9. Correlation Heatmap
10. BMI Box Plot
11. Calories Burned Histogram
12. Disease Risk Distribution


WEBSITE:

Homepage should contain:
Header
Sidebar
Dashboard Title
8 KPI Cards
Graph Section
Dataset Summary
Top 20 Records Table
Display every graph using HTML image tags.


FILTERS:

Gender
Age
Health Category
Disease Risk
Smoking Status
Stress Level
BMI Range

