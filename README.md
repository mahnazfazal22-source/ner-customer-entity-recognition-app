# Named Entity Recognition (NER) Application

## 1. Project Overview

This project is a Named Entity Recognition (NER) application developed using Python, Streamlit, and Hugging Face Transformers.

The application identifies and extracts named entities from user-provided text. It uses a fine-tuned machine learning model hosted on Hugging Face.

Named Entity Recognition is a Natural Language Processing (NLP) task that identifies important information in text, such as people, organizations, locations, dates, and other named entities.

## 2. Project Objectives

The main objectives of this project are:

- To develop an application using a trained NER model.
- To identify named entities from user-provided text.
- To connect a Hugging Face model with a user-friendly application.
- To display extracted entities and their confidence scores.
- To make the application easy to use.

## 3. Features

- Simple and user-friendly interface.
- Text input for users.
- Automatic named entity extraction.
- Displays identified entities in a table.
- Shows entity labels and confidence scores.
- Loads the trained model directly from Hugging Face.

## 4. Technologies Used

The following technologies and libraries are used:

- **Python:** Main programming language.
- **Streamlit:** Used to develop the web application interface.
- **Hugging Face Transformers:** Used to load and run the trained NER model.
- **PyTorch:** Deep learning framework.
- **Pandas:** Used to organize and display extracted entities.

## 5. Hugging Face Model

The application uses the trained NER model hosted on Hugging Face.

**Model Repository:**

https://huggingface.co/Mahnazfazal/ner-customer-entity-recognition

The application automatically downloads the model when it runs for the first time.

## 6. Project Structure

```text
ner-customer-entity-recognition-app/
│
├── app.py
├── requirements.txt
└── README.md
```

### File Description

- `app.py`: Contains the source code of the NER application.
- `requirements.txt`: Contains the Python libraries required to run the application.
- `README.md`: Provides project information and setup instructions.

## 7. Installation and Setup

Follow these steps to run the application on your computer.

### Step 1: Clone the Repository

Open a terminal or command prompt and run:

```bash
git clone https://github.com/mahnazfazal22-source/ner-customer-entity-recognition-app.git
```

### Step 2: Open the Project Folder

```bash
cd ner-customer-entity-recognition-app
```

### Step 3: Install Required Libraries

Run the following command:

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

### Step 5: Open the Application

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open this URL in your web browser to use the application.

## 8. How to Use the Application

1. Open the NER application in your browser.
2. Enter a sentence or paragraph in the text input area.
3. Click the **Extract Entities** button.
4. The application processes the text using the trained NER model.
5. View the identified entities, their labels, and confidence scores in the results table.

## 9. Example

**Input Text:**

```text
Sara works at Microsoft in London.
```

The application processes the sentence and displays the entities recognized by the trained model.

The actual results depend on the model's predictions.

## 10. Conclusion

This project demonstrates how a trained Named Entity Recognition model can be integrated into a simple web application.

By using Streamlit and Hugging Face Transformers, users can enter text and identify named entities through an easy-to-use interface.

The project combines Natural Language Processing, machine learning, and web application development.

## 11. Project Links

- **GitHub Repository:** https://github.com/mahnazfazal22-source/ner-customer-entity-recognition-app
- **Hugging Face Model:** https://huggingface.co/Mahnazfazal/ner-customer-entity-recognition
