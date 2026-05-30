from audio_features import load_dataset

X, y = load_dataset('../dataset')

print("Features shape:", X.shape)
print("Labels shape:", y.shape)
print("Sample label values:", set(y))
