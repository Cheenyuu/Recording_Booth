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
pause = False

def audio_callback(indata, frames, time, status):
    recording.append(indata.copy())

def voice_recording():

    global stream
    global recording_time
    recording_time = f"{datetime.now().day}-{datetime.now().month}-{datetime.now().year} {datetime.now().hour}-{datetime.now().minute}-{datetime.now().second}"

    stream = sd.InputStream(
        samplerate = freq,
        channels = 1,
        callback = audio_callback
    )
    if pause:
        print("resuming recording...")
    else:
        print("recording...")
    stream.start()

def pause_recording():
    print("pausing...")
    pause = True
    stream.stop()
    stream.close()

def stop_recording():
    stream.stop() 
    stream.close()
        
    print(f"[{recording_time}] recording completed! saving...")
    
    audio_data = np.concatenate(recording, axis = 0)
    recording.clear()
    wv.write(f"recordings/recording-{recording_time}.wav", audio_data, freq, sampwidth = 2)
    return audio_data

#GUI
root = tk.Tk()
root.title("Recording Booth")
root.geometry("300x150")

button_start = ttk.Button(
    root, text = "Start", command = voice_recording
)

button_pause = ttk.Button(
    root, text = "Pause", command = pause_recording
)

button_stop = ttk.Button(
    root, text = "Stop", command = stop_recording
)

button_start.pack(pady = 10)
button_pause.pack(pady = 10)
button_stop.pack(pady = 10)

root.mainloop()