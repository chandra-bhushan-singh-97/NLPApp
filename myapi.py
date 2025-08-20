import nlpcloud
import json
from langdetect import detect_langs, DetectorFactory
import re
import spacy


# Ensure reproducible results
DetectorFactory.seed = 0

class API:
    def __init__(self):
        # Initialize NLP Cloud client with your credentials
        self.client = nlpcloud.Client("finetuned-llama-3-70b", "c30156b5d2567a3cf0445d305bc62dea4269069a", gpu=True)
        
        # Load spaCy English model once
        self.nlp = spacy.load("en_core_web_sm")
    
    def sentiment_analysis(self, text, target=None):
        try:
            if target:
                response = self.client.sentiment(text, target=target)
            else:
                response = self.client.sentiment(text)
            return response
        except Exception as e:
            return {"error": str(e)}
    
    


    
    
    def ner(self, text):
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
    
    
    def language_detection(self, text):
        """
        Splits text into segments and detects language per segment.
        Aggregates confidences weighted by segment length.
        Returns: {'languages': [ {'language': code, 'confidence': float}, ... ] }
        """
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
            except:
                continue

        result = []
        if total_len:
            for code, weighted in counts.items():
                confidence = round(weighted / total_len, 4)
                result.append({"language": code, "confidence": confidence})
            result.sort(key=lambda x: x["confidence"], reverse=True)

        return {"languages": result}
