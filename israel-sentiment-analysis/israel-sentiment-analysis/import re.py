import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download stopwords dan wordnet dari nltk
nltk.download('stopwords')
nltk.download('wordnet')

# Inisialisasi objek lemmatizer dan stopwords
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def clean_text(text):
    # Hapus URL, mention, dan hashtag
    text = re.sub(r'http\S+|www\S+|https\S+|\@\w+|\#\w+', '', text)
    
    # Hapus tanda baca dan karakter khusus
    text = re.sub(r'[^\w\s]', '', text)
    
    # Ubah teks menjadi huruf kecil
    text = text.lower()
    
    # Hapus angka
    text = re.sub(r'\d+', '', text)
    
    # Hapus stopwords
    text = ' '.join([word for word in text.split() if word not in stop_words])
    
    # Lemmatization
    text = ' '.join([lemmatizer.lemmatize(word) for word in text.split()])
    
    return text

# Contoh penggunaan
sample_text = "This is an example tweet! Visit http://example.com @username #hashtag"
cleaned_text = clean_text(sample_text)
print(cleaned_text)
