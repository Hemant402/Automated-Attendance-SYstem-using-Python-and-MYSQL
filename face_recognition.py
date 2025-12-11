from sys import path
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
import mysql.connector
import cv2
import numpy as np
from tkinter import messagebox
from time import strftime
from datetime import datetime

class Face_Recognition:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition Panel")

        # Header image
        img = Image.open(r"/Users/hemantmarasini/Documents/Python_Test_Projects/Images_GUI/banner.jpg")
        img = img.resize((1366, 130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        # Background image
        bg1 = Image.open(r"Images_GUI/bg2.jpg")
        bg1 = bg1.resize((1366, 768), Image.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)

        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=768)

        title_lb1 = Label(bg_img, text="Welcome to Face Recognition Panel",
                          font=("verdana", 30, "bold"), bg="white", fg="navyblue")
        title_lb1.place(x=0, y=0, width=1366, height=45)

        # Button
        std_img_btn = Image.open(r"Images_GUI/f_det.jpg")
        std_img_btn = std_img_btn.resize((180, 180), Image.LANCZOS)
        self.std_img1 = ImageTk.PhotoImage(std_img_btn)

        std_b1 = Button(bg_img, command=self.face_recog, image=self.std_img1, cursor="hand2")
        std_b1.place(x=600, y=170, width=180, height=180)

        std_b1_1 = Button(bg_img, command=self.face_recog, text="Face Detector", cursor="hand2",
                          font=("tahoma", 15, "bold"), bg="white", fg="navyblue")
        std_b1_1.place(x=600, y=350, width=180, height=45)

    # ============ Attendance ==============
    def mark_attendance(self, i, r, n):
        from datetime import datetime

        today = datetime.now().strftime("%d/%m/%Y")
        time_now = datetime.now().strftime("%H:%M:%S")

        # Read existing records
        with open("attendance.csv", "r+", newline="\n") as f:
            lines = f.readlines()

            # Check if this ID already recorded today
            for line in lines:
                data = line.strip().split(",")

                if len(data) < 6:
                    continue  # skip malformed lines

                stored_id = data[0].strip()
                stored_date = data[4].strip()

                # If same ID AND same date → skip
                if stored_id == str(i) and stored_date == today:
                    return  # already marked today

            # --- If reached here → mark attendance ---
            f.write(f"\n{i}, {r}, {n}, {time_now}, {today}, Present")

    # ============ Face Recognition ==============
    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])

                # Convert prediction to confidence
                confidence = int(100 * (1 - predict / 300))  # 0–100%
                accuracy_text = f"Accuracy: {confidence}%"

                # Database connection
                conn = mysql.connector.connect(username='root', password='', host='localhost',
                                               database='face_recognition', port=3306)
                cursor = conn.cursor()

                cursor.execute("select Name from student where Student_ID=" + str(id))
                n = "+".join(cursor.fetchone())

                cursor.execute("select Roll_No from student where Student_ID=" + str(id))
                r = "+".join(cursor.fetchone())

                cursor.execute("select Student_ID from student where Student_ID=" + str(id))
                i = "+".join(str(x) for x in cursor.fetchone())

                if confidence > 75:
                    cv2.putText(img, f"Student_ID:{i}", (x, y - 90),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (64, 15, 223), 2)
                    cv2.putText(img, f"Name:{n}", (x, y - 65),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (64, 15, 223), 2)
                    cv2.putText(img, f"Roll-No:{r}", (x, y - 40),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (64, 15, 223), 2)
                    cv2.putText(img, accuracy_text, (x, y - 15),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 200, 0), 2)

                    self.mark_attendance(i, r, n)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 15),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 0), 2)
                    cv2.putText(img, accuracy_text, (x, y - 40),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 255), 2)

                coord = [x, y, w, y]

            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (200, 20, 200), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("clf.xml")

        videoCap = cv2.VideoCapture(0)

        while True:
            ret, img = videoCap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Face Detector", img)

            if cv2.waitKey(1) == 13:  # Press Enter to exit
                break

        videoCap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
