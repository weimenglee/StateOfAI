import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from sklearn.manifold import TSNE
from gensim.models import Word2Vec
from nltk.tokenize import word_tokenize
import pandas as pd
import numpy as np
import nltk

df = pd.read_csv('IMDB Dataset.csv')
nltk.download('punkt')

# just use the first 2 reviews
corpus = df['review'][:2]

# tokenizing the corpus
tokenized_corpus = [word_tokenize(sentence.lower()) for sentence in corpus]

# training the Word2Vec model
model = Word2Vec(sentences=tokenized_corpus, vector_size=5, window=2, min_count=1, sg=1)
print(len(model.wv.index_to_key))

# get the words from the model's vocabulary
words = list(model.wv.index_to_key)

# extract the word vectors
word_vectors = np.array([model.wv[word] for word in words])

# Step 1: Reduce dimensionality using t-SNE to 3D
tsne = TSNE(n_components=3, random_state=0)
word_vectors_3d = tsne.fit_transform(word_vectors)

# Step 2: Plot the words in 3D space
fig = plt.figure(figsize=(15, 15))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(word_vectors_3d[:, 0], word_vectors_3d[:, 1], word_vectors_3d[:, 2])

# annotate each point with the corresponding word
for i, word in enumerate(words):
    ax.text(word_vectors_3d[i, 0], word_vectors_3d[i, 1], word_vectors_3d[i, 2], word, fontsize=9)

# set plot titles and labels
ax.set_title("3D Visualization of Word Embeddings")
ax.set_xlabel("t-SNE Component 1")
ax.set_ylabel("t-SNE Component 2")
ax.set_zlabel("t-SNE Component 3")
plt.show()