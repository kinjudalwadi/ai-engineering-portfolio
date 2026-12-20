# Handwritten Digit Recognition using ANN

## Project Overview
This project uses an Artificial Neural Network (ANN) to recognize handwritten digits from 0 to 9 using the MNIST dataset.

The model is developed using TensorFlow and Keras and achieves **97.94% test accuracy**.

## Dataset
- Dataset: MNIST
- Training Images: 60,000
- Testing Images: 10,000
- Image Dimensions: 28 × 28 pixels
- Classes: 10 (Digits 0–9)

## Technologies Used
- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Scikit-learn

## Model Architecture
1. Flatten Layer
2. Dense Layer – 128 neurons (ReLU)
3. Dense Layer – 64 neurons (ReLU)
4. Output Layer – 10 neurons (Softmax)

## Model Performance

| Metric | Result |
|---|---:|
| Test Accuracy | 97.94% |
| Correct Predictions | 9,794 |
| Incorrect Predictions | 206 |
| Test Samples | 10,000 |

## Project Workflow
1. Load the MNIST dataset.
2. Explore and visualize handwritten digit images.
3. Normalize image pixel values.
4. Build an ANN model.
5. Train the model using training data.
6. Evaluate model performance.
7. Generate predictions.
8. Analyze errors using a confusion matrix.
9. Save and reload the trained model.

## Key Learnings
- Artificial Neural Networks
- Deep Learning fundamentals
- Data preprocessing and normalization
- Model training and evaluation
- Classification metrics
- Confusion matrix and error analysis
- Saving and loading trained models

## Limitations
- Model is trained on 28×28 grayscale MNIST images.
- Real-world handwritten images may produce lower accuracy.
- The model is not deployed as a production application.

## Future Improvements
- Implement CNN-based digit recognition.
- Build a Streamlit web application.
- Enable users to draw digits and get predictions.

## Project Status
Completed – Educational Deep Learning Project.
