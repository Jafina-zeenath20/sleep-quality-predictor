# sleep_quality_predictor.py

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import numpy as np

# Sample dataset (for demo purposes)
data = {
    'SleepDuration': [6, 7, 5, 8, 7, 6, 4, 9, 7, 6],
    'CaffeineIntake': ['Low', 'High', 'Moderate', 'Low', 'Moderate', 'High', 'High', 'Low', 'Moderate', 'Low'],
    'ExerciseDuration': [30, 10, 0, 40, 20, 15, 5, 50, 25, 35],
    'ScreenTimeBeforeBed': [60, 180, 120, 30, 90, 150, 200, 20, 100, 50],
    'StressLevel': [3, 8, 7, 2, 5, 6, 9, 1, 4, 2],
    'SleepInterruptions': ['No', 'Yes', 'Yes', 'No', 'No', 'Yes', 'Yes', 'No', 'No', 'No'],
    'SleepQuality': ['Good', 'Poor', 'Poor', 'Good', 'Average', 'Poor', 'Poor', 'Good', 'Average', 'Good']
}

df = pd.DataFrame(data)

# Encode categorical data
le_caffeine = LabelEncoder()
df['CaffeineIntake'] = le_caffeine.fit_transform(df['CaffeineIntake'])

le_interruptions = LabelEncoder()
df['SleepInterruptions'] = le_interruptions.fit_transform(df['SleepInterruptions'])

le_quality = LabelEncoder()
df['SleepQuality'] = le_quality.fit_transform(df['SleepQuality'])

# Features and target
X = df.drop('SleepQuality', axis=1)
y = df['SleepQuality']

# Train a simple Random Forest model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Tkinter UI
def predict_sleep_quality():
    try:
        sleep_duration = float(sleep_duration_entry.get())
        caffeine = le_caffeine.transform([caffeine_combobox.get()])[0]
        exercise = float(exercise_entry.get())
        screen_time = float(screen_time_entry.get())
        stress = int(stress_scale.get())
        interruptions = le_interruptions.transform([interruptions_var.get()])[0]

        features = np.array([[sleep_duration, caffeine, exercise, screen_time, stress, interruptions]])
        prediction = model.predict(features)[0]
        predicted_quality = le_quality.inverse_transform([prediction])[0]

        tips = []
        if screen_time > 90:
            tips.append("Reduce screen time before bed.")
        if exercise < 20:
            tips.append("Increase your exercise duration.")
        if stress > 5:
            tips.append("Practice relaxation techniques before sleep.")

        messagebox.showinfo("Prediction Result", f"Predicted Sleep Quality: {predicted_quality}\n\nTips:\n- " + "\n- ".join(tips))
    except Exception as e:
        messagebox.showerror("Error", f"Invalid input: {e}")

# Main window
root = tk.Tk()
root.title("Sleep Quality Predictor")
root.geometry("400x450")

# UI Elements
tk.Label(root, text="Sleep Quality Predictor", font=("Arial", 16)).pack(pady=10)

tk.Label(root, text="Sleep Duration (hours)").pack()
sleep_duration_entry = tk.Entry(root)
sleep_duration_entry.pack()

tk.Label(root, text="Caffeine Intake").pack()
caffeine_combobox = ttk.Combobox(root, values=le_caffeine.classes_.tolist())
caffeine_combobox.pack()
caffeine_combobox.current(0)

tk.Label(root, text="Exercise Duration (minutes)").pack()
exercise_entry = tk.Entry(root)
exercise_entry.pack()

tk.Label(root, text="Screen Time Before Bed (minutes)").pack()
screen_time_entry = tk.Entry(root)
screen_time_entry.pack()

tk.Label(root, text="Stress Level (0-10)").pack()
stress_scale = tk.Scale(root, from_=0, to=10, orient=tk.HORIZONTAL)
stress_scale.pack()

tk.Label(root, text="Sleep Interruptions").pack()
interruptions_var = tk.StringVar(value="No")
tk.Radiobutton(root, text="Yes", variable=interruptions_var, value="Yes").pack()
tk.Radiobutton(root, text="No", variable=interruptions_var, value="No").pack()

tk.Button(root, text="Predict Sleep Quality", command=predict_sleep_quality, bg="blue", fg="white").pack(pady=20)

root.mainloop()
