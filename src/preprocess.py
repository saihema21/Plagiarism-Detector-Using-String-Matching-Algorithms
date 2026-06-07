import re

def read_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def clean_text(text):
    # Convert to lowercase
    text = text.lower()

    # Remove special characters and punctuation
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text