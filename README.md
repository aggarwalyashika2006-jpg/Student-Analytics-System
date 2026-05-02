# 📊 Student Analytics System (Machine Learning Project)

> 🚀 A data-driven system that analyzes student behavior and predicts academic performance using Machine Learning.


---

## 📌 Overview

This project focuses on analyzing student habits and predicting their academic outcomes using ML models.

Instead of only predicting marks, this system emphasizes **behavior-based insights** such as:

* Study patterns
* Attendance consistency
* Screen time impact
* Academic history

---

## 🎯 Objective

To build a system that can:

✔ Predict student performance
✔ Analyze key influencing factors
✔ Provide simple performance feedback
✔ Demonstrate real-world ML workflow

---

## 🧠 Machine Learning Approach

* Type: Supervised Learning (Regression)

* Model Used:

  * Decision Tree Regressor 🌳

* Evaluation Metric:

  * R² Score

---

## 🏗️ Workflow

```text
Data Generation → Preprocessing → Model Training → Prediction → Output Analysis
```

---

## ⚙️ Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Streamlit

---

## 📊 Features

✅ Synthetic dataset generation
✅ Behavior-based feature design
✅ Model training & evaluation
✅ Prediction system
✅ Interactive Streamlit dashboard
✅ Performance categorization

* 🎛️ User input sliders
* 📊 Prediction output
* ⚠️ Performance category

---

## 🚀 How to Run

### 1. Clone Repository

```bash
git clone https://github.com/your-username/Student-Analytics-System.git
cd Student-Analytics-System
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Train Model

```bash
python src/train.py
```

### 4. Run App

```bash
python -m streamlit run app.py
```

---

## 📁 Project Structure

```text
Student-Analytics-System/
│
├── src/
│   ├── data_gen.py
│   ├── train.py
│   ├── predict.py
│
├── models/
│   └── model.pkl
│
├── outputs/
├── images/
├── app.py
├── README.md
└── requirements.txt
```

---

## 📈 Sample Output

* Predicted Score: 68.2
* Category: Moderate Performance

---

## 💡 Key Insights

* Higher study time improves results
* Consistent attendance has strong impact
* Excessive screen time reduces performance

---

## 🚀 Future Enhancements

* Add more behavioral features
* Improve model accuracy
* Integrate real-world dataset
* Deploy API for predictions

---

## 👨‍💻 Author

Yashika Aggarwal

---

## ⭐ Support

If you found this useful:

⭐ Star the repository
🔁 Fork and improve

---

> 💬 *“Understanding behavior is the first step to improving performance.”*
