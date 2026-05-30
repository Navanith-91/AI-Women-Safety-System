import sys
import time
sys.path.append('../backend')
from alert import send_alert

import sounddevice as sd
import numpy as np
import librosa
import joblib

model = joblib.load('../model/distress_model.pkl')
scaler = joblib.load('../model/scaler.pkl')

SAMPLE_RATE = 22050
DURATION = 3  # seconds
THRESHOLD = 0.3      # lowered for demo
ALERT_COOLDOWN = 20  # seconds
last_alert_time = 0

def extract_mfcc_from_audio(audio, sr):
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=40)
    return np.mean(mfcc.T, axis=0)

print("🎙️ Listening... Speak now")

while True:
    audio = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1)
    sd.wait()

    audio = audio.flatten()
    features = extract_mfcc_from_audio(audio, SAMPLE_RATE)
    features = scaler.transform([features])

    prob = model.predict_proba(features)[0][1]
    current_time = time.time()

    if prob > THRESHOLD and (current_time - last_alert_time) > ALERT_COOLDOWN:
        print(f"🚨 DISTRESS DETECTED! (Confidence: {prob:.2f})")
        send_alert()
        last_alert_time = current_time
    else:
        print(f"🙂 Normal sound (Confidence: {prob:.2f})")
