import logging
from transformers import pipeline

logger = logging.getLogger(__name__)

class EmotionEngine:
    def __init__(self):
        logger.info("Initializing NLP Emotion Engine (Zero-Shot Classifier)...")
        # Using a fast, lightweight distillation of BERT for zero-shot classification
        self.classifier = pipeline(
            "zero-shot-classification",
            model="typeform/distilbert-base-uncased-mnli",
            device=-1 # CPU
        )
        
        # Define granular situational emotions with intensity degrees
        self.candidate_labels = [
            # Excitement
            "slightly excited", "excited", "very excited",
            # Sadness
            "slightly sad", "sad", "very sad",
            # Anger
            "annoyed", "angry", "furious",
            # Concern
            "concerned", "very concerned",
            # Surprise
            "surprised", "shocked",
            # Inquisitive
            "curious", "highly inquisitive",
            # Defaults/Others
            "patient and calming", "guilty and apologetic", "neutral"
        ]

    def analyze_emotion(self, text: str) -> dict:
        """
        Analyzes the text input and maps it to a situational emotional state.
        Returns the top predicted emotion and its confidence.
        """
        if not text.strip():
            return {"top_emotion": "neutral", "confidence": 1.0, "all_scores": {}}
            
        result = self.classifier(text, self.candidate_labels)
        
        top_emotion = result['labels'][0]
        confidence = result['scores'][0]
        all_scores = dict(zip(result['labels'], result['scores']))
        
        return {
            "top_emotion": top_emotion,
            "confidence": confidence,
            "all_scores": all_scores
        }
