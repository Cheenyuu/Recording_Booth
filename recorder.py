# import required libraries
import sounddevice as sd
from datetime import datetime
import numpy as np
from scipy.io.wavfile import write
import wavio as wv
import tkinter as tk
from tkinter import ttk

#so the recording is saved as a numpy
freq = 44100

recording = []
def audio_callback(indata, frames, time, status):
    recording.append(indata.copy())

def voice_recording():

    duration = 5

    global stream
    global recording_time

    recording_time = f"{datetime.now().day}-{datetime.now().month}-{datetime.now().year} {datetime.now().hour}-{datetime.now().minute}-{datetime.now().second}"

    recording.clear()

    stream = sd.InputStream(
        samplerate = freq,
        channels = 1,
        callback = audio_callback
    )

    print("recording...")
    stream.start()

def stop_recording():
    stream.stop()

    print(f"[{recording_time}] recording completed! saving...")
    
    stream.close()

    audio_data = np.concatenate(recording, axis = 0)
    
    wv.write(f"recording-{recording_time}.wav", recording, freq, sampwidth = 2)
    return audio_data


root = tk.Tk()
root.title("Recording Booth")
root.geometry("300x150")

button = ttk.Button(
    root, text = "Start", command = voice_recording
)
button2 = ttk.Button(
    root, text = "Stop", command = stop_recording
)

button.pack(pady = 20)
button2.pack(pady = 20)

root.mainloop()