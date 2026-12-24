# Bio-Pharmaceutical Data Science & Python Curriculum

Welcome to the **Bio-Pharmaceutical Data Science Curriculum**. This repository contains a complete hands-on learning environment designed for pharmacy, pharmacology, biophysics, and bioinformatics students across all technical levels—from complete programming beginners to advanced data practitioners.

---

## 📋 Course Overview & Outcomes

This curriculum bridges foundational computer science concepts with real-world pharmaceutical applications such as pharmacokinetic (PK) modeling, adverse drug reaction (ADR) analysis, dosage calculations, and machine learning-driven drug classification.

### Course Outcomes (CO)
| CO No. | Description |
| :--- | :--- |
| **CO 1** | Explain the fundamentals of Python programming, including variables, data types, operators, and libraries. |
| **CO 2** | Analyze program logic using control structures (conditionals, loops) and reusable functions. |
| **CO 3** | Organize, manipulate, and retrieve data using Python data structures, NumPy arrays, and file handling. |
| **CO 4** | Analyze pharmaceutical and healthcare datasets using `pandas`. |
| **CO 5** | Visualize and scientifically interpret pharmaceutical data using `matplotlib`. |

---

## 🛠️ Environment Setup & Getting Started

### 1. Prerequisites
- **Python 3.10+**
- **Node.js 18+** (Required only for the local AI Tutor web app)

### 2. Python Environment Setup
Clone or navigate to the repository directory and run:

```bash
# Create a Python virtual environment
python3 -m venv myvenv

# Activate the virtual environment
# On Linux/macOS:
source myvenv/bin/activate
# On Windows (Command Prompt):
myvenv\Scripts\activate.bat
# On Windows (PowerShell):
myvenv\Scripts\Activate.ps1

# Install required Python packages
pip install -r requirements.txt
```

### 3. Node.js & AI Tutor Setup (Optional local LLM helper)
```bash
# Install Node.js dependencies
npm install

# Start the interactive B.Pharm AI Tutor server
node server.js
```
*Access the AI Tutor interface at `http://127.0.0.1:3000` in your web browser. (Note: Requires a running local [Ollama](https://ollama.com/) instance with `llama3.2` model).*

---

## 📁 Repository Structure

```
biopharma-curriculum/
│
├── syllabus.txt           # Official 5-Unit course syllabus and outcomes
├── data/
│   └── drug200.csv        # Kaggle Drug Classification dataset (200 patient records)
├── lab.py                 # Applied ML Lab: Decision Tree Drug Classifier using scikit-learn
├── server.js              # Express.js server providing an AI RAG Tutor for lecture notes
├── requirements.txt       # Python package dependencies (pandas, scikit-learn, numpy, etc.)
├── package.json           # Node.js project configurations
└── README.MD              # Course guide and comprehensive learning resource
```

---

## 📚 Unit-by-Unit Learning Guide

---

### Unit I: Introduction to Python Programming

#### Key Concepts & Explanations
- **IDEs vs. Text Editors**: Integrated Development Environments (Jupyter Notebook, VS Code, PyCharm) provide code autocompletion, integrated debugging, and variable inspection—critical when working with complex pharmacological formulas.
- **Variables & Data Types**:
  - `int`: Patient count, dose counts (e.g., `dosage_mg = 500`)
  - `float`: Plasma drug concentrations, elimination rates (e.g., `half_life_hrs = 4.5`)
  - `str`: Drug names, administration routes (e.g., `drug_name = "Amoxicillin"`)
  - `bool`: Bioavailability status, adverse effect flag (e.g., `is_approved = True`)
- **Type Casting & Operators**: Converting strings from user inputs into numbers (`float("25.5")`) and executing arithmetic (`+`, `-`, `*`, `/`, `**`).

#### Code Example: Storing Patient Metadata & Drug Concentration
```python
# Unit I: Variables, Data Types, and Operators in Biopharma
drug_name = "Paracetamol"
dose_mg = 500.0
weight_kg = 70.0

# Calculate dose per body weight (mg/kg)
dose_per_kg = dose_mg / weight_kg

print(f"Drug: {drug_name}")
print(f"Calculated Dose: {dose_per_kg:.2f} mg/kg")
```

#### Practice Exercises
1. **Beginner**: Write a script that prompts for a patient's name and age, then calculates their age in months.
2. **Advanced**: Write a program that calculates drug concentration reduction after 1 half-life using $C_1 = C_0 \times 0.5$.

---

### Unit II: Control Structures & Functions

#### Key Concepts & Explanations
- **Conditionals (`if`, `elif`, `else`)**: Used to determine dosing tiers based on patient parameters (e.g., pediatric vs. adult, renal clearance thresholds).
- **Loops (`for`, `while`)**: Simulating repeated dosing schedules over discrete time steps.
- **Functions**: Encapsulating pharmaceutical calculations (e.g., BMI, Body Surface Area, Creatinine Clearance) for reusability and modularity.

#### Code Example: Dosage & BMI Calculation Functions
```python
# Unit II: Modular Functions for Clinical & Pharmaceutical Calculations

def calculate_bmi(weight_kg, height_m):
    """Calculates Body Mass Index (BMI)."""
    if height_m <= 0:
        raise ValueError("Height must be greater than 0.")
    return weight_kg / (height_m ** 2)

def calculate_pediatric_dose(adult_dose_mg, age_years):
    """Calculates pediatric dosage using Young's Rule."""
    if age_years < 1:
        return 0.0  # Infant dosage requires specialized care
    return adult_dose_mg * (age_years / (age_years + 12))

# Clinical Simulation
patient_bmi = calculate_bmi(68.0, 1.75)
child_dose = calculate_pediatric_dose(500, 6)

print(f"Patient BMI: {patient_bmi:.2f}")
print(f"Child Dose (6 y.o.): {child_dose:.2f} mg")
```

#### Practice Exercises
1. **Beginner**: Create an `if-elif-else` block categorizing BMI as Underweight (<18.5), Normal (18.5–24.9), Overweight (25–29.9), or Obese (≥30).
2. **Advanced**: Use a `for` loop to print the remaining amount of a 100 mg drug over 5 half-lives.

---

### Unit III: Data Structures & File Handling

#### Key Concepts & Explanations
- **Data Structures**:
  - `list`: Ordered collections (e.g., time points `[0, 1, 2, 4, 8]`).
  - `tuple`: Immutable records (e.g., fixed coordinates or drug properties `("Aspirin", 180.16)`).
  - `dict`: Key-value pairs for structured patient records (`{"patient_id": 101, "BP": "HIGH"}`).
- **NumPy Arrays**: Vectorized operations for fast mathematical computing over large drug screening matrices.
- **File Handling**: Reading and writing structured CSV datasets containing lab results and clinical trial outputs.

#### Code Example: NumPy Vectorized Dosing & Dictionary Patient Record
```python
# Unit III: NumPy Arrays & Structured Patient Records
import numpy as np

# Patient profile dictionary
patient_profile = {
    "id": "P-2026-01",
    "age": 45,
    "bp": "HIGH",
    "cholesterol": "HIGH",
    "na_to_k": 22.4
}

# Vectorized drug concentration decay across time points using NumPy
time_hours = np.array([0, 1, 2, 4, 6, 8, 12])
initial_conc = 100.0  # mg/L
k_elimination = 0.15  # 1/hr

# C(t) = C0 * exp(-k * t)
concentrations = initial_conc * np.exp(-k_elimination * time_hours)

print(f"Patient ID: {patient_profile['id']}")
print(f"Time points (hrs): {time_hours}")
print(f"Concentrations (mg/L): {np.round(concentrations, 2)}")
```

#### Practice Exercises
1. **Beginner**: Create a list of 5 drug names and use slicing to display the first 3.
2. **Advanced**: Create a 2D NumPy array representing a 3x3 assay plate and calculate column-wise mean absorbances.

---

### Unit IV: Data Handling with Pandas

#### Key Concepts & Explanations
- **Pandas Series & DataFrames**: Tabular structures ideal for medical records and trial datasets.
- **Dataset Inspection**: Using `.head()`, `.tail()`, `.info()`, `.describe()`, and `.value_counts()`.
- **Data Cleaning**: Handling missing (`NaN`) values, type conversions, and filtering out invalid clinical entries.
- **Filtering & Aggregation**: Subsetting data by clinical conditions (e.g., `BP == 'HIGH'`) and grouping by target outcomes.

#### Code Example: Analyzing `data/drug200.csv`
```python
# Unit IV: Inspecting & Manipulating Pharmaceutical Datasets with Pandas
import pandas as pd

# Load dataset
df = pd.read_csv('data/drug200.csv')

# Inspect top rows & structure
print("--- Dataset Head ---")
print(df.head())

print("\n--- Summary Statistics ---")
print(df.describe())

# Data Filtering: Find high blood pressure patients with Na_to_K > 15
high_risk = df[(df['BP'] == 'HIGH') & (df['Na_to_K'] > 15)]
print(f"\nHigh-risk patient count: {len(high_risk)}")

# Grouping & Aggregation: Average Na_to_K ratio by prescribed drug class
group_stats = df.groupby('Drug')['Na_to_K'].agg(['mean', 'std', 'count'])
print("\n--- Na_to_K Ratio by Prescribed Drug ---")
print(group_stats)
```

#### Practice Exercises
1. **Beginner**: Load `data/drug200.csv` and count how many male vs. female patients are in the dataset.
2. **Advanced**: Filter patients aged over 50 with Normal BP and calculate their average cholesterol level distribution.

---

### Unit V: Data Visualization with Matplotlib

#### Key Concepts & Explanations
- **Plot Types**:
  - **Line Plot**: Pharmacokinetic Concentration vs. Time curves.
  - **Histogram**: Patient age distribution or biomarker spreads.
  - **Scatter Plot**: Sodium-to-Potassium ratio vs. Age.
  - **Box Plot**: Distribution of drug response values across treatment cohorts.
- **Scientific Interpretation**: Annotating plots with therapeutic windows, peak concentration ($C_{max}$), time to peak ($T_{max}$), and legends.

#### Code Example: Oral vs. IV Concentration-Time Curve & Dissolution Profile
```python
# Unit V: Plotting Pharmacokinetic Concentration Curves
import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 12, 100)

# IV Bolus: C(t) = C0 * exp(-kel * t)
c_iv = 100 * np.exp(-0.45 * t)

# Oral Administration: One-compartment model C(t) = (Ka*F*D)/(Vd*(Ka-Kel)) * (exp(-Kel*t) - exp(-Ka*t))
ka, kel = 1.2, 0.35
c_oral = 140 * (np.exp(-kel * t) - np.exp(-ka * t))

plt.figure(figsize=(8, 5))
plt.plot(t, c_iv, label='IV Bolus', color='crimson', linestyle='--')
plt.plot(t, c_oral, label='Oral Tablet', color='navy', linewidth=2)

plt.axhline(y=20, color='gray', linestyle=':', label='Minimum Effective Conc. (MEC)')
plt.title('Pharmacokinetic Profile: IV vs. Oral Administration')
plt.xlabel('Time (Hours)')
plt.ylabel('Plasma Concentration (mg/L)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save plot or display
plt.savefig('pk_profile.png')
print("Saved PK Profile plot to pk_profile.png")
```

#### Practice Exercises
1. **Beginner**: Plot a bar chart showing the frequency of each drug in `data/drug200.csv`.
2. **Advanced**: Create a scatter plot of `Age` (x-axis) vs. `Na_to_K` (y-axis), color-coded by `Drug` response.

---

## 🧪 Applied Machine Learning Lab (`lab.py`)

The repository includes a ready-to-run Python lab (`lab.py`) that applies supervised machine learning to predict drug prescriptions based on patient clinical parameters.

### Dataset Feature Summary (`data/drug200.csv`)
- **`Age`**: Patient age (numeric).
- **`Sex`**: Gender (`M`, `F`).
- **`BP`**: Blood Pressure Level (`HIGH`, `NORMAL`, `LOW`).
- **`Cholesterol`**: Cholesterol Level (`HIGH`, `NORMAL`).
- **`Na_to_K`**: Sodium to Potassium ratio in blood (numeric).
- **`Drug` (Target Label)**: Prescribed drug class (`DrugY`, `drugA`, `drugB`, `drugC`, `drugX`).

### Pipeline Architecture in `lab.py`
1. **Data Preprocessing**: Uses `ColumnTransformer` with `OneHotEncoder` to convert categorical variables (`Sex`, `BP`, `Cholesterol`) into numerical binary vectors while passing numeric columns (`Age`, `Na_to_K`) through unchanged.
2. **Train/Test Stratification**: Splits data into 75% training and 25% testing sets with label stratification.
3. **Decision Tree Classification**: Trains a `DecisionTreeClassifier` with `max_depth=4` to learn clinical decision rules.

### Running the Lab
```bash
python lab.py
```

#### Sample Expected Output:
```text
Shape: (200, 6)
Missing values:
 Age            0
Sex            0
BP             0
Cholesterol    0
Na_to_K        0
Drug           0
dtype: int64
Drug class counts:
 Drug
DrugY    91
drugX    54
drugA    23
drugC    16
drugB    16
Name: count, dtype: int64
Held-out accuracy: 0.98
              precision    recall  f1-score   support

       DrugY       1.00      1.00      1.00        23
       drugA       1.00      1.00      1.00         6
       drugB       1.00      1.00      1.00         4
       drugC       1.00      1.00      1.00         4
       drugX       0.93      0.93      0.93        13

    accuracy                           0.98        50
   macro avg       0.99      0.99      0.99        50
weighted avg       0.98      0.98      0.98        50

Educational demonstration only; do not use for drug selection.
```

---

## 🤖 Interactive Local AI Tutor (`server.js`)

`server.js` provides a lightweight, offline-first educational web interface built with Express.js.
(Not fully tested - Experimental work)

### How It Works
- **Retrieval Augmented Generation (RAG)**: Scans any text notes placed inside a `notes/` directory, extracts key keyword matches, and supplies context excerpts to a local LLM via [Ollama](https://ollama.com/).
- **Modes**:
  - **Explain Mode**: Explains concepts and defines key biopharma terms based strictly on your lecture notes.
  - **Quiz Mode**: Dynamically generates practice exam questions with grounded answer keys.
- **Safety & Disclaimers**: Hardcoded system prompts ensure the tutor acts purely as an educational guide and refuses to provide clinical or prescribing advice.

---

## 📖 Quick Bio-Pharma Data Reference Cheat Sheet

| Parameter / Metric | Formula / Concept | Clinical / Pharmacological Meaning |
| :--- | :--- | :--- |
| **Elimination Rate ($k_{el}$)** | $k_{el} = \frac{\ln(2)}{t_{1/2}}$ | Fraction of drug eliminated per unit time. |
| **Half-Life ($t_{1/2}$)** | $t_{1/2} = \frac{0.693}{k_{el}}$ | Time required for plasma concentration to decrease by 50%. |
| **Na to K Ratio (`Na_to_K`)** | $\text{Serum Na}^+ / \text{Serum K}^+$ | Key factor in hypertension management; ratio > 15 frequently dictates selection of specific therapeutics like `DrugY`. |
| **Clearance ($CL$)** | $CL = V_d \times k_{el} = \frac{\text{Dose}}{\text{AUC}}$ | Volume of plasma cleared of drug per unit time. |

---

## ⚖️ License & Disclaimer

This curriculum and code repository are for **educational and scientific research purposes only**. 
Models generated by `lab.py` and answers provided by `server.js` must never be used for clinical decision-making, direct patient care, or drug prescribing.
