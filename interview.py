INTERVIEW_QUESTIONS = {
    "AI Engineer": [
        "What is Artificial Intelligence?",
        "What is the difference between AI and Machine Learning?",
        "What is supervised learning?",
        "Explain overfitting and underfitting.",
        "What is a neural network?",
        "What is Natural Language Processing?",
        "What is the difference between TensorFlow and PyTorch?",
        "What is feature scaling?",
        "What is gradient descent?",
        "Explain the working of a machine learning model."
    ],

    "Machine Learning Engineer": [
        "What is Machine Learning?",
        "Explain supervised and unsupervised learning.",
        "What is a training dataset?",
        "What is a testing dataset?",
        "What is overfitting?",
        "What is cross-validation?",
        "Explain KNN.",
        "Explain Decision Tree.",
        "What is Random Forest?",
        "What is feature engineering?"
    ],

    "Data Scientist": [
        "What is Data Science?",
        "What is data preprocessing?",
        "What is the difference between NumPy and Pandas?",
        "What is a DataFrame?",
        "What is data visualization?",
        "What is correlation?",
        "What is regression?",
        "What is hypothesis testing?",
        "What is SQL?",
        "How do you handle missing values?"
    ],

    "Python Developer": [
        "What is Python?",
        "What are Python data types?",
        "What is a function?",
        "Explain OOP concepts.",
        "What is inheritance?",
        "What is exception handling?",
        "What is a list comprehension?",
        "What is the difference between list and tuple?",
        "What is Flask?",
        "What is an API?"
    ]
}


def get_questions(selected_role):
    return INTERVIEW_QUESTIONS.get(
        selected_role,
        INTERVIEW_QUESTIONS["AI Engineer"]
    )