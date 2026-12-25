from enum import Enum
from pydantic import BaseModel

class SentimentEnum(str, Enum):
    POSITIVE = "Positive"
    NEGATIVE = "Negative"
    NEUTRAL = "Neutral"
    
class CustomerComplaint(BaseModel):
    sentiment: SentimentEnum
    
    
complaint1= CustomerComplaint(sentiment="Positive")
print(complaint1)
print("Sentiment:", complaint1.sentiment)
print("Sentiment value:", complaint1.sentiment.value)

# complaint2= CustomerComplaint(sentiment="angry") # ERROR: ValueError: 'angry' is not a valid SentimentEnum