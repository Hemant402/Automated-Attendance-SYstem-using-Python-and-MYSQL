# from sys import path
# from tkinter import*
# from tkinter import ttk
# from PIL import Image,ImageTk
# import os
# import mysql.connector
# import cv2
# import numpy as np
# from tkinter import messagebox
#
# class Train:
#
#     def __init__(self,root):
#         self.root=root
#         self.root.geometry("1366x768+0+0")
#         self.root.title("Train Pannel")
#
#         # This part is image labels setting start
#         # first header image
#         img=Image.open(r"/Users/hemantmarasini/Documents/Python_Test_Projects/Images_GUI/banner.jpg")
#         img=img.resize((1366,130),Image.LANCZOS)
#         self.photoimg=ImageTk.PhotoImage(img)
#
#         # set image as lable
#         f_lb1 = Label(self.root,image=self.photoimg)
#         f_lb1.place(x=0,y=0,width=1366,height=130)
#
#         # backgorund image
#         bg1=Image.open(r"/Users/hemantmarasini/Documents/Python_Test_Projects/Images_GUI/t_bg1.jpg")
#         bg1=bg1.resize((1366,768),Image.LANCZOS)
#         self.photobg1=ImageTk.PhotoImage(bg1)
#
#         # set image as lable
#         bg_img = Label(self.root,image=self.photobg1)
#         bg_img.place(x=0,y=130,width=1366,height=768)
#
#
#         #title section
#         title_lb1 = Label(bg_img,text="Welcome to Training Pannel",font=("verdana",30,"bold"),bg="white",fg="navyblue")
#         title_lb1.place(x=0,y=0,width=1366,height=45)
#
#         # Create buttons below the section
#         # -------------------------------------------------------------------------------------------------------------------
#         # Training button 1
#         std_img_btn=Image.open(r"/Users/hemantmarasini/Documents/Python_Test_Projects/Images_GUI/t_btn1.png")
#         std_img_btn=std_img_btn.resize((180,180),Image.LANCZOS)
#         self.std_img1=ImageTk.PhotoImage(std_img_btn)
#
#         std_b1 = Button(bg_img,command=self.train_classifier,image=self.std_img1,cursor="hand2")
#         std_b1.place(x=600,y=170,width=180,height=180)
#
#         std_b1_1 = Button(bg_img,command=self.train_classifier,text="Train Dataset",cursor="hand2",font=("tahoma",15,"bold"),bg="white",fg="navyblue")
#         std_b1_1.place(x=600,y=350,width=180,height=45)
#
#     # ==================Create Function of Traing===================
#     def train_classifier(self):
#         data_dir=("data_img")
#         path=[os.path.join(data_dir,file) for file in os.listdir(data_dir)]
#
#         faces=[]
#         ids=[]
#
#         for image in path:
#             img=Image.open(image).convert('L') # conver in gray scale
#             imageNp = np.array(img,'uint8')
#             id=int(os.path.split(image)[1].split('.')[1])
#
#             faces.append(imageNp)
#             ids.append(id)
#
#             cv2.imshow("Training",imageNp)
#             cv2.waitKey(1)==13
#
#         ids=np.array(ids)
#
#         #=================Train Classifier=============
#         clf= cv2.face.LBPHFaceRecognizer_create()
#         clf.train(faces,ids)
#         clf.write("clf.xml")
#
#         cv2.destroyAllWindows()
#         messagebox.showinfo("Result","Training Dataset Complated!",parent=self.root)
#
#
#
#
# if __name__ == "__main__":
#     root=Tk()
#     obj=Train(root)
#     root.mainloop()
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import cv2
import numpy as np

class Train:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Train Panel")

        # Header image
        img = Image.open(r"/Users/hemantmarasini/Documents/Python_Test_Projects/Images_GUI/banner.jpg")
        img = img.resize((1366,130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        # Background
        bg1 = Image.open(r"/Users/hemantmarasini/Documents/Python_Test_Projects/Images_GUI/t_bg1.jpg")
        bg1 = bg1.resize((1366,768), Image.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)
        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=768)

        # Title
        title_lb1 = Label(bg_img, text="Welcome to Training Panel", font=("verdana", 30, "bold"),
                          bg="white", fg="navyblue")
        title_lb1.place(x=0, y=0, width=1366, height=45)

        # Train button image
        std_img_btn = Image.open(r"/Users/hemantmarasini/Documents/Python_Test_Projects/Images_GUI/t_btn1.png")
        std_img_btn = std_img_btn.resize((180, 180), Image.LANCZOS)
        self.std_img1 = ImageTk.PhotoImage(std_img_btn)

        std_b1 = Button(bg_img, command=self.train_classifier, image=self.std_img1, cursor="hand2")
        std_b1.place(x=600, y=170, width=180, height=180)

        std_b1_1 = Button(bg_img, command=self.train_classifier, text="Train Dataset", cursor="hand2",
                          font=("tahoma", 15, "bold"), bg="white", fg="navyblue")
        std_b1_1.place(x=600, y=350, width=180, height=45)

    def train_classifier(self):
        data_dir = "data_img"

        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Directory '{data_dir}' not found!", parent=self.root)
            return

        files = [f for f in os.listdir(data_dir) if os.path.isfile(os.path.join(data_dir, f))]
        if not files:
            messagebox.showwarning("Warning", f"No images found in '{data_dir}'!", parent=self.root)
            return

        faces = []
        ids = []

        for image_file in files:
            try:
                filepath = os.path.join(data_dir, image_file)
                img = Image.open(filepath).convert('L')
                imageNp = np.array(img, 'uint8')

                # Assumes filenames like "user.1.jpg"
                parts = image_file.split('.')
                if len(parts) < 3 or not parts[1].isdigit():
                    print(f"Skipping invalid file: {image_file}")
                    continue
                id = int(parts[1])

                faces.append(imageNp)
                ids.append(id)

                # Optional: show a small preview without blocking
                cv2.imshow("Training Preview", imageNp)
                cv2.waitKey(1)
            except Exception as e:
                print(f"Error processing {image_file}: {e}")
                continue

        if not faces:
            messagebox.showerror("Error", "No valid images to train!", parent=self.root)
            cv2.destroyAllWindows()
            return

        try:
            ids = np.array(ids)
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces, ids)
            clf.write("clf.xml")
            cv2.destroyAllWindows()
            messagebox.showinfo("Result", "Training Dataset Completed Successfully!", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to train classifier: {e}", parent=self.root)
            cv2.destroyAllWindows()

if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
