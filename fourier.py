# import statements; note that packages may need to be installed
import numpy as np
import matplotlib.pyplot as plt
import pyaudio
import random
import PySimpleGUI as sg
from scipy.fft import fft, ifft
from scipy.io import wavfile

# reading the audio file
file = "seagull.wav"
rate, data = wavfile.read(file)

# making sure there is only one channel, and if there is a left speaker and right speaker, avg the audio
if len(data.shape) > 1:
    data = data.mean(axis = 1)

# normalize the data so that max value has magnitude of 1 (so comparing relative amplitudes of diff audios is possible)
data = data / np.max(np.abs(data))

# fast fourier transform code
dataLength = len(data)
fftValues = np.fft.fft(data)
frequencies = np.fft.fftfreq(dataLength, d = 1/rate)

# remove negative values to avoid redundancy (conugate symmetry)
fftValues = fftValues[0:(dataLength // 2)]
frequencies = frequencies[0:(dataLength // 2)]

""" Demo 1 (Showcasing Original Audio)
# isolating important frequencies by indices (sorting the values themselves could potentially mismatch magnitude and frequency)
numFreq = 10
indices = np.argsort(np.abs(fftValues))[-numFreq:]
fftValues = np.abs(fftValues)
newFreq = frequencies[indices]
newAmplitude = fftValues[indices]
newIndices = np.argsort(np.abs(newAmplitude))[::-1]
print("Top Frequencies:")
for i in newIndices:
    print(f"{newFreq[i]:.0f} Hz | Amplitude: {newAmplitude[i]:.0f}")
plt.figure(figsize=(10, 5))
plt.plot(frequencies, fftValues, color = "#010A0C", linewidth=0.5, alpha=0.9)
plt.title("The Result of a Fourier Transform")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.xlim(0, 4500)
plt.show()
"""

""" Demo 2 (Audio Compression)
# constructing another audio array that only contains the frequencies we want, and then reverting it back to time series domain
dataLength = len(data)
fftValues = np.fft.fft(data)
frequencies = np.fft.fftfreq(dataLength, d = 1/rate)
numFreq = int(.1 * len(frequencies))
indices = np.argsort(np.abs(fftValues))[-numFreq:]
filteredAudio = np.zeros_like(fftValues, dtype = complex)
filteredAudio[indices] = fftValues[indices]
reconstructedAudio = np.fft.ifft(filteredAudio)
reconstructedAudio = reconstructedAudio.real
reconstructedAudio /= np.max(np.abs(reconstructedAudio))

# writing as audio (32767 b/c wav files use 16-bit integers for amplitudes)
wavfile.write("10%Demo2.wav", rate, (reconstructedAudio * 32767).astype(np.int16))
"""

""" Demo 3 (Audio Source Filtering)
fftValues = np.fft.fft(data)
frequencies = np.fft.fftfreq(dataLength, d = 1/rate)
filter = 1525
filteredAudio = fftValues.copy()
filteredAudio[np.abs(frequencies) <= filter] = 0
reconstructedAudio = np.fft.ifft(filteredAudio)
reconstructedAudio = reconstructedAudio.real
reconstructedAudio /= np.max(np.abs(reconstructedAudio))
wavfile.write("FilteringSeagulls.wav", rate, (reconstructedAudio * 32767).astype(np.int16))
"""

""" Demo 4 (Denoising)"""
file = "music.wav"
rate, data = wavfile.read(file)
if len(data.shape) > 1:
    data = data.mean(axis = 1)
data = data / np.max(np.abs(data))
data += .02 * np.random.randn(len(data))
data = data / np.max(np.abs(data))
fftValues = np.fft.fft(data)
frequencies = np.fft.fftfreq(dataLength, d = 1/rate)
filteredAudio = fftValues.copy()
reconstructedAudio = np.fft.ifft(filteredAudio)
reconstructedAudio = reconstructedAudio.real
reconstructedAudio /= np.max(np.abs(reconstructedAudio))
wavfile.write("noisyaudio.wav", rate, (reconstructedAudio * 32767).astype(np.int16))

filteredAudio = fftValues.copy()
filteredAudio[np.abs(fftValues) <= .015 * np.max(np.abs(fftValues))] = 0
reconstructedAudio = np.fft.ifft(filteredAudio)
reconstructedAudio = reconstructedAudio.real
reconstructedAudio /= np.max(np.abs(reconstructedAudio))
wavfile.write("denoisedaudio.wav", rate, (reconstructedAudio * 32767).astype(np.int16))
