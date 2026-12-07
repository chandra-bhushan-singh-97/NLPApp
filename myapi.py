
import re
import spacy

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from langdetect import detect_langs, DetectorFactory

# Reproducible language detection
DetectorFactory.seed = 0


class API:

    def __init__(self):

        # 1. Initialize VADER Sentiment Analyzer
        self.sentiment_analyzer = SentimentIntensityAnalyzer()

        # 2. Load spaCy English model
        self.nlp = spacy.load("en_core_web_sm")

        print("VADER initialized successfully!")
        print("spaCy model loaded successfully!")


    # =====================================
    # 1. SENTIMENT ANALYSIS - VADER
    # =====================================

    def sentiment_analysis(self, text, target=None):

        try:
            scores = self.sentiment_analyzer.polarity_scores(text)

            return {
                "sentiment": {
                    "negative": scores["neg"],
                    "neutral": scores["neu"],
                    "positive": scores["pos"],
                    "compound": scores["compound"]
                }
            }

        except Exception as e:
            return {"error": str(e)}


    # =====================================
    # 2. NAMED ENTITY RECOGNITION - SPACY
    # =====================================

    def ner(self, text):

        try:
            doc = self.nlp(text)

            entities = []

            for ent in doc.ents:
                entities.append({
                    "text": ent.text,
                    "label": ent.label_,
                    "start": ent.start_char,
                    "end": ent.end_char
                })

            return {"entities": entities}

        except Exception as e:
            return {"error": str(e)}


    # =====================================
    # 3. LANGUAGE DETECTION - LANGDETECT
    # =====================================

    def language_detection(self, text):

        try:
            segments = re.split(r'[।\.\?\!]| और |,', text)

            counts = {}
            total_len = 0

            for seg in segments:

                seg = seg.strip()

                if not seg:
                    continue

                total_len += len(seg)

                try:
                    for ld in detect_langs(seg):

                        code = ld.lang
                        prob = ld.prob

                        counts.setdefault(code, 0.0)
                        counts[code] += prob * len(seg)

                except Exception:
                    continue

            result = []

            if total_len:

                for code, weighted in counts.items():

                    confidence = round(
                        weighted / total_len, 4
                    )

                    result.append({
                        "language": code,
                        "confidence": confidence
                    })

                result.sort(
                    key=lambda x: x["confidence"],
                    reverse=True
                )

            return {"languages": result}

        except Exception as e:
            return {"error": str(e)}
