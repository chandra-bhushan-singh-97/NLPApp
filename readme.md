# NLPApp – Natural Language Processing Desktop Application

A Python-based desktop application that performs three essential Natural Language Processing (NLP) tasks: **Sentiment Analysis, Named Entity Recognition (NER), and Language Detection**.

NLPApp provides a simple graphical interface where users can enter text and analyze it using locally running Python NLP libraries. It does not require an external NLP API or API token.

---

## Overview

Natural Language Processing (NLP) is a branch of Artificial Intelligence that enables computers to understand, interpret, and analyze human language.

NLPApp demonstrates how different NLP techniques can be integrated into a Python desktop application.

### Key Features

- **Sentiment Analysis:** Determines whether text expresses positive, negative, or neutral sentiment.
- **Named Entity Recognition (NER):** Identifies entities such as people, organizations, locations, and dates.
- **Language Detection:** Detects the language of the input text.
- **Desktop GUI:** Provides an interactive interface built with Python Tkinter.
- **Local Processing:** Processes text using locally installed NLP libraries without requiring an external API.

---

## Architecture

The application follows a modular architecture in which the graphical interface, application logic, database operations, and NLP processing are separated.

```text
                  USER
                    |
                    v
          +-------------------+
          |    Tkinter GUI    |
          |   Login / Home    |
          +-------------------+
                    |
                    v
          +-------------------+
          |      app.py       |
          | Application Logic |
          +-------------------+
             /       |       \
            /        |        \
           v         v         v
      +---------+ +---------+ +----------------+
      | mydb.py | | myapi.py| | User Interface |
      | Database| | NLP     | | Result Display |
      | Logic   | | Methods | |                |
      +---------+ +---------+ +----------------+
                       |
          +------------+-------------+
          |            |             |
          v            v             v
       +------+     +------+    +------------+
       | VADER|     | spaCy|    | langdetect |
       +------+     +------+    +------------+
          |            |             |
          v            v             v
       Sentiment      NER       Language
       Analysis                 Detection
```

---

## Technologies & Libraries

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Desktop graphical user interface |
| Pillow (PIL) | Image processing and resizing |
| VADER | Sentiment Analysis |
| spaCy | Named Entity Recognition |
| langdetect | Language Detection |
| JSON | Local data storage |

---

## NLP Features Explained

### 1. Sentiment Analysis – VADER

VADER (Valence Aware Dictionary and sEntiment Reasoner) is a rule-based sentiment analysis tool designed primarily for English text.

It analyzes the emotional tone of text and returns four scores:

- Negative
- Neutral
- Positive
- Compound

**Example Input:**

"I absolutely love this product! The quality is excellent."

**Compound Score Interpretation:**

| Compound Score | Sentiment |
|---|---|
| Greater than or equal to +0.05 | Positive |
| Between -0.05 and +0.05 | Neutral |
| Less than or equal to -0.05 | Negative |

### 2. Named Entity Recognition – spaCy

Named Entity Recognition identifies important information within a text, such as people, organizations, locations, and dates.

spaCy uses a pre-trained English language model to recognize entities.

**Example Input:**

"Sundar Pichai is the CEO of Google. He lives in California."

**Expected Entities:**

| Entity | Category |
|---|---|
| Sundar Pichai | PERSON |
| Google | ORG |
| California | GPE |

### 3. Language Detection – langdetect

The langdetect library identifies the language of the provided text and returns language codes with confidence estimates.

**Example Inputs:**

| Input | Detected Language |
|---|---|
| Hello, how are you? | English (en) |
| Bonjour, comment allez-vous? | French (fr) |
| Hola, ¿cómo estás? | Spanish (es) |
| मुझे Python सीखना पसंद है। | Hindi (hi) |

---

## Project Structure

```text
NLPApp/
│
├── app.py                  # Main application and GUI
├── myapi.py                # NLP processing methods
├── mydb.py                 # Database operations
├── db.json                 # Local user data
├── settings.cfg            # Application settings
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files
│
├── resources/
│   ├── logo8.png
│   ├── favicon.ico
│   └── ...
│
└── README.md
```

Note: `.venv/` is the local Python virtual environment and should not be committed to GitHub.

---

## Installation & Setup

Follow these steps to run NLPApp on your local machine.

### Prerequisites

- Python 3.12 or compatible Python version
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/chandra-bhushan-singh-97/NLPApp.git
```

### Step 2: Navigate to the Project Directory

```bash
cd NLPApp
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Step 4: Activate the Virtual Environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

If you do not have a requirements.txt file yet, install the dependencies manually:

```bash
python -m pip install pycountry Pillow langdetect spacy vaderSentiment
```

### Step 6: Download the spaCy Language Model

```bash
python -m spacy download en_core_web_sm
```

This model is required for English Named Entity Recognition.

### Step 7: Run the Application

```bash
python app.py
```

The NLPApp desktop application should now launch.

---

## How to Use

1. Launch the application using `python app.py`.
2. Log in through the application interface.
3. Navigate to the main dashboard.
4. Select the NLP feature you want to use.
5. Enter your text in the input field.
6. Run the analysis.
7. View the generated results in the application.

---

## Why Local NLP Processing?

The original application depended on an external NLP API. The application has now been updated to use locally installed Python libraries.

**Benefits:**

- No external NLP API dependency.
- No API token or API key required.
- No external API rate limits.
- No per-request API charges.
- Text processing happens locally.
- Works offline after the required packages and language model are installed.

---

## Limitations

- VADER is designed primarily for English sentiment analysis and may not provide reliable results for other languages.
- spaCy's entity recognition depends on its selected pre-trained language model.
- Language detection may be less accurate for very short or ambiguous text.
- Required Python packages and the spaCy language model must be installed before running the application.

---

## Future Enhancements

Possible improvements for future versions include:

- Support for additional languages in sentiment analysis.
- Improved NLP model accuracy.
- Exporting analysis results into CSV or PDF.
- Adding visualization dashboards for sentiment scores.
- Improving the graphical user interface.
- Adding more NLP capabilities such as text summarization and keyword extraction.

---

## Author

**Chandra Bhushan Singh**

GitHub: [chandra-bhushan-singh-97](https://github.com/chandra-bhushan-singh-97)

---

## License

Add a license file if you intend to distribute this project under an open-source license.
