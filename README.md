# 🌿 Plant Disease Prediction System

A deep learning-based web application for **plant disease classification** using the **PlantVillage dataset** and a **ResNet model**.  
The project includes model training, evaluation, a user-friendly **Streamlit UI**, and **Docker** containerization for easy deployment.

---

## 📌 Project Overview

This project aims to classify plant leaf diseases from images using a pretrained **ResNet** model with transfer learning.  
The model was trained on the **PlantVillage dataset**, which contains 38 classes of healthy and diseased plant leaves.

The system allows users to upload a plant leaf image through a simple **Streamlit interface**, and the model predicts the disease class with a confidence score.

---

## 🗂 Dataset

The dataset used in this project is the **PlantVillage Dataset** from Kaggle:

**Dataset Link:**  
[PlantVillage Dataset on Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset)

- Number of classes: **38**
- Includes healthy and diseased leaf images
- Used for multi-class image classification

---

## 🧠 Model Used

- **Model:** ResNet
- **Approach:** Transfer Learning
- The final classification layer was modified to match the **38 classes**

---

## 📊 Model Performance

The model achieved the following results:

- **Training Accuracy:** `98.7%`
- **Validation Accuracy:** `97.5%`
- **Test Accuracy:** `97.2%`

---

## 🖼 Workflow

<img width="850" height="500" alt="image" src="https://github.com/user-attachments/assets/3fc07f26-cb8a-42c0-b78f-0d2407ce69dc" />

## 💻 Live Demo Preview

<img width="1878" height="600" alt="image" src="https://github.com/user-attachments/assets/40cd4fbd-c856-4fdc-ad5e-fd205783a5dd" />
