# 📄 Plagiarism Detector Using String Matching Algorithms

A Data Structures and Algorithms (DSA) based plagiarism detection system that identifies duplicate and similar text content using classical string matching algorithms such as Naive String Matching, Knuth-Morris-Pratt (KMP), and Rabin-Karp. The project preprocesses documents, calculates similarity scores, generates plagiarism reports, and provides a simple Streamlit dashboard for visualization.

---

## 🚀 Project Overview

Plagiarism detection is widely used in academic institutions, publishing platforms, content management systems, and online learning environments to identify copied or duplicated content.

This project demonstrates how fundamental DSA concepts can be applied to solve a real-world problem by comparing text documents and generating plagiarism analysis reports.

---

## 🎯 Objectives

- Detect duplicate text between documents.
- Implement classical string matching algorithms.
- Calculate plagiarism percentage.
- Generate plagiarism reports.
- Visualize results through a dashboard.
- Demonstrate practical applications of DSA concepts.

---

## ✨ Features

- Text File Reading
- Text Preprocessing
- Naive String Matching
- KMP Algorithm Implementation
- Rabin-Karp Algorithm Implementation
- Similarity Percentage Calculation
- Matched Word Detection
- Report Generation
- Streamlit Dashboard
- Plagiarism Risk Analysis
- Data Visualization using Charts

---

## 🏗️ Project Workflow

```text
Input Documents
        │
        ▼
Text Preprocessing
        │
        ▼
Naive Matching
        │
        ▼
KMP Algorithm
        │
        ▼
Rabin-Karp Algorithm
        │
        ▼
Similarity Calculation
        │
        ▼
Matched Content Detection
        │
        ▼
Plagiarism Report Generation
        │
        ▼
Dashboard Visualization
```

---

## 🧠 DSA Concepts Used

- String Matching Algorithms
- Pattern Searching
- Hashing
- Rolling Hash
- Sliding Window Technique
- Arrays
- Dictionaries
- Sets
- Time Complexity Analysis
- Text Processing

---

## ⚙️ Algorithms Implemented

### 1. Naive String Matching

Compares text patterns directly and identifies matching words.

**Time Complexity:** O(n × m)

---

### 2. Knuth-Morris-Pratt (KMP)

Uses the Longest Prefix Suffix (LPS) array to avoid redundant comparisons.

**Time Complexity:** O(n + m)

---

### 3. Rabin-Karp

Uses rolling hash techniques to efficiently find matching patterns.

**Average Time Complexity:** O(n + m)

---

## 📂 Project Structure

```text
Plagiarism-Detector-String-Matching/
│
├── documents/
│   ├── original.txt
│   └── submitted.txt
│
├── images/
│   ├── image1.png
│   ├── image2.png
│   ├── image3.png
│   ├── image4.png
│   ├── image5.png
│   └── image6.png
│
├── outputs/
│   └── report.txt
│
├── src/
│   ├── preprocess.py
│   ├── naive_match.py
│   ├── kmp.py
│   ├── rabin_karp.py
│   ├── similarity.py
│   └── report.py
│
├── dashboard.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Plagiarism-Detector-Using-String-Matching-Algorithms.git

cd Plagiarism-Detector-Using-String-Matching-Algorithms
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Project

### Command Line Version

```bash
python main.py
```

### Dashboard Version

```bash
streamlit run dashboard.py
```

---

## 📊 Sample Output

```text
===== PLAGIARISM ANALYSIS =====

Plagiarism Percentage: 75.0%

Matched Words:

algorithms
and
are
computer
concepts
data
find
important
inside
matching
patterns
science
string
structures
text
```

---

## 📸 Project Screenshots

### Project Structure

![Project Structure](images/image1.png)

### Text Preprocessing Output

![Text Preprocessing](images/image2.png)

### Naive Matching Output

![Naive Matching](images/image3.png)

### KMP Algorithm Output

![KMP Output](images/image4.png)

### Rabin-Karp Output

![Rabin-Karp Output](images/image5.png)

### Plagiarism Analysis Report

![Plagiarism Report](images/image6.png)

---

## 📈 Applications

- Universities and Colleges
- Academic Integrity Systems
- Content Verification Platforms
- Publishing Industry
- E-Learning Platforms
- Document Verification Systems

---

## 🎓 Learning Outcomes

Through this project, I gained hands-on experience with:

- DSA-based problem solving
- String Matching Algorithms
- Pattern Searching Techniques
- Hashing Concepts
- Text Processing
- File Handling
- Report Generation
- Dashboard Development
- Real-World Software Design

---

## 🔮 Future Enhancements

- PDF Document Support
- DOCX File Support
- Multiple File Comparison
- Highlight Copied Sentences
- Advanced Similarity Detection
- MinHash and Winnowing
- FastAPI Backend
- Database Integration
- AI-Based Semantic Similarity Detection

---

## 👨‍💻 Author

S. Hemalatha

Data Structures & Algorithms Enthusiast | Python Developer | Software Engineering Student

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.