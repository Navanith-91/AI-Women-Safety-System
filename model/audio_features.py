import librosa
import numpy as np
import os

def extract_mfcc(file_path, max_pad_len=40):
    audio, sr = librosa.load(file_path, sr=None)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=40)
    mfcc_scaled = np.mean(mfcc.T, axis=0)
    return mfcc_scaled

def load_dataset(base_path):
    X, y = [], []
    labels = {'normal': 0, 'distress': 1}

    for label in labels:
        folder = os.path.join(base_path, label)
        for file in os.listdir(folder):
            if file.endswith('.wav'):
                file_path = os.path.join(folder, file)
                features = extract_mfcc(file_path)
                X.append(features)
                y.append(labels[label])

    return np.array(X), np.array(y)
