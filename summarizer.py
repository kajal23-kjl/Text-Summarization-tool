import nltk
nltk.download('punkt_tab')
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# Ensure required NLTK datasets are downloaded
nltk.download('punkt')
nltk.download('stopwords')

def summarize_text(text, summary_ratio=0.3):
    stopWords = set(stopwords.words("english"))
    words = word_tokenize(text)

    # Build frequency table of words
    freqTable = dict()
    for word in words:
        word = word.lower()
        if word in stopWords or not word.isalpha():
            continue
        freqTable[word] = freqTable.get(word, 0) + 1

    # Score sentences based on word frequencies
    sentences = sent_tokenize(text)
    sentenceValue = dict()

    for sentence in sentences:
        for word, freq in freqTable.items():
            if word in sentence.lower():
                sentenceValue[sentence] = sentenceValue.get(sentence, 0) + freq

    # Determine average sentence score for filtering
    sumValues = sum(sentenceValue.values())
    if len(sentenceValue) == 0:
        return ""
    average = int(sumValues / len(sentenceValue))

    # Select sentences above average, limited by summary_ratio
    summary_sentences = [
        s for s in sentences if sentenceValue.get(s, 0) > average
    ]
    # Limit summary to desired ratio of original content
    summary_count = max(1, int(len(sentences) * summary_ratio))
    summary = ' '.join(summary_sentences[:summary_count])
    return summary

if __name__ == "__main__":
    input_text = """Artificial intelligence (AI) is transforming numerous industries and aspects of everyday 
    life. With advancements in machine learning, deep learning, and natural language processing, AI systems 
    now excel at recognizing speech, understanding language, analyzing data, and even making decisions.
Businesses use AI for customer service through chatbots, fraud detection, and personalized recommendations.
In healthcare, AI assists in diagnosing diseases, predicting patient outcomes, and improving treatment plans.
Despite its benefits, AI raises concerns around job displacement, fairness, and privacy, necessitating ethical 
guidelines and ongoing research.
As AI continues to evolve, it is crucial for societies to balance innovation with responsible use and regulation.
The integration of AI in education is revolutionizing personalized learning, enabling teachers to identify student
 needs more effectively and cater to diverse learning styles.

"""

    concise_summary = summarize_text(input_text, summary_ratio=0.3)
    print("Original Article:\n", input_text)
    print("\nConcise Summary:\n", concise_summary)



