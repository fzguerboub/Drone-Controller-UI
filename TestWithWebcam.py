# Import Statements
from tkinter import *
import cv2
import time
import threading
from PIL import Image, ImageTk

# Window
window = Tk()
window.geometry("1920x1080")
window.title("Tello Drone Controller")

# Background
bg = PhotoImage(file="Resources/Icons/User Interface Background.png")
label = Label(window, image=bg)
label.place(x=0, y=0)

# Camera Button
def take_picture():
    cap = cv2.VideoCapture(0)
    ret = cap.grab()
    ret, frame = cap.retrieve()
    cv2.imwrite(f'Resources/Images/{time.time()}.jpg', frame)
    threading.Thread(target=stream_video).start()

BtnCamera_Image = PhotoImage(file="Resources/Icons/Camera.png")
BtnCamera = Button(image=BtnCamera_Image, bg="#0048E8", command=take_picture)
BtnCamera.place(x=604.6, y=51.5)

# Video Streaming
def stream_video():
    cap = cv2.VideoCapture(0)
    stream_label = Label(window)
    stream_label.place(x=800, y=0)
    while True:
        ret, frame = cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = cv2.resize(frame, (1120, 1080))
            image = Image.fromarray(frame)
            photo = ImageTk.PhotoImage(image=image)
            stream_label.config(image=photo)
            stream_label.image = photo
            window.update()
        else:
            cap.release()

# Start video streaming in a new thread
threading.Thread(target=stream_video).start()

# Start tkinter main loop
window.mainloop()
