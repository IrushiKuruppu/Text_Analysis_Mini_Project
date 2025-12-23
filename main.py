import string
from collections import Counter
import matplotlib.pyplot as plt

final_words = []
emotion_list = []
stop_words = ["i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself",
                  "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself",
                  "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that",
                  "these",
                  "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "having",
                  "do",
                  "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while",
                  "of", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "before",
                  "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over", "under",
                  "again",
                  "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both",
                  "each",
                  "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so",
                  "than",
                  "too", "very", "s", "t", "can", "will", "just", "don", "should", "now"]


def cleaning_process(text):
    # Convert the text to lower case
    lowercase = text.lower()
    # Remove punctuation mark
    cleaned_text = lowercase.translate(str.maketrans('','',string.punctuation))
    # Tokanized words
    tokens = cleaned_text.split()

    for word in tokens:
        if word not in stop_words:
            final_words.append(word)

    # Return the results
    return final_words


def NLP_emotion_algorithem(cleaned_text):
    final_list = cleaned_text
    with open('emotions.txt','r') as file:
        for line in file:
            clear_line = line.replace('\n','').replace(',','').replace("'",'').strip()
            word,emotion = clear_line.split(':')


            if word in final_list:
                emotion_list.append(emotion)

    return emotion_list

def get_counter():
    word_occuring = Counter(emotion_list)
    return word_occuring




# Main function
if __name__ == '__main__':
    text  = open('read.txt', encoding='utf-8').read()
    cleaned_text = cleaning_process(text)
    # print(cleaned_text)
    emotions = NLP_emotion_algorithem(cleaned_text)
    print(emotions)
    word_occuring = get_counter()
    print(word_occuring)

    # Plotting the emotions on the graph
    fig, ax1 = plt.subplots()
    ax1.bar(word_occuring.keys(), word_occuring.values())
    fig.autofmt_xdate()
    plt.savefig('graph.png')
    plt.show()

