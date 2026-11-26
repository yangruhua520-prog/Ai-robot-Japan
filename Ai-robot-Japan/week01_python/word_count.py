import re
from collections import Counter

def word_count(text):
    """Count words and show interesting statistics"""
    words = re.findall(r'\b\w+\b', text.lower())
    word_freq = Counter(words)
    
    print(f"📊 Total words: {len(words)}")
    print(f"🎯 Unique words: {len(word_freq)}")
    print(f"\n🏆 Top 5 most common words:")
    for word, count in word_freq.most_common(5):
        print(f"   '{word}': {count} times {'🔥' * min(count, 5)}")
    
    return word_freq

# Fun example
sample_text = """
Python is awesome! Python is fun, Python is powerful.
I love coding in Python. Python makes me happy.
"""

if __name__ == "__main__":
    word_count(sample_text)