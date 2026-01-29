#// Importing Libraries
import tkinter as tk
from tkinter import *
from tkinter.font import Font
import PIL
from PIL import ImageTk, Image
import customtkinter
import time
import asyncio
import random
import mysql.connector

#// Main Frame Creation
mainFrame = tk.Tk()
mainFrame.title("TMPA")

root = tk.Frame(mainFrame)
root.place(relx=0,rely=0,relwidth=1,relheight=1)

#// Fullscreen Setup
screen_width = mainFrame.winfo_screenwidth()
screen_height = mainFrame.winfo_screenheight()
mainFrame.geometry(f"{screen_width}x{screen_height}")
mainFrame.state('zoomed')
mainFrame.configure(bg="#151529")

bg1 = PhotoImage(file="GradientBackground.png")
bg2 = PhotoImage(file="Red Gradient.png")
imageBG = Label(root, image = bg1)
imageBG.place(x=0,y=0)

def on_button_click_exit_settings():
    root.tkraise()
    
bigFont = "Rethink Sans"
nextfont = "arial"
lastfont = "gill sans"

#// Title Labels
titleLabelOne = tk.Label(root, text="Task Manager", height=1, width = 12, bg="#617291", fg="#FFFFFF", font=("Rethink Sans", 30))
titleLabelOne.place(x=276,y=350)
titleLabelTwo = tk.Label(root, text="Planning Application", height=1, width = 17, bg="#617291", fg="#FFFFFF", font=("Rethink Sans", 30))
titleLabelTwo.place(x=276,y=405)

#// Button Click Home
def home_button_click():
    root.tkraise()
    
#// Creating Task Frame
createTasksFrame = tk.Frame(mainFrame)
createTasksFrame.place(relx=0,rely=0,relwidth=1,relheight=1)
imageBG = Label(createTasksFrame, image = bg1)
imageBG.place(x=0,y=0)
bar1 = tk.Canvas(createTasksFrame, bg="#6F7E8F",height=65, width=1744, highlightbackground="#000000")
bar1.place(x=88,y=2)
borderBackground = tk.Canvas(bar1, height=45,width=132,bg="#FFFFFF")
borderBackground.place(x=4,y=9)
homeButtonBackgroundOne = tk.Canvas(bar1, height=47,width=134,bg="#081552", borderwidth=0, highlightthickness=0)
homeButtonBackgroundOne.place(x=5,y=10)
homeButtonOne = tk.Button(bar1, bg="#081552",height = 1, width=10, text="Home", fg="#FFFFFF", font=("Rethink Sans",17), command=home_button_click, borderwidth=0, highlightthickness=0)
homeButtonOne.place(x=5,y=10)

createTaskLabel = tk.Label(createTasksFrame, height=1, width=10, fg="#FFFFFF", bg="#617291", text="Create Task", font=("Rethink Sans",23))
createTaskLabel.place(x=300,y=250)

#// Task Input Variables and Functions
nameVar = StringVar()
descVar = StringVar()
dateVar = StringVar()

tempNameVar = StringVar()
tempDescVar = StringVar()
tempDateVar = StringVar()

savedNameVar = BooleanVar()
savedNameVar.set(False)
savedDateVar = BooleanVar()
savedDateVar.set(False)

#// Task Input Labels, Entries, and Buttons
def on_submit_task_name():
    nameVar.set(taskNameInput.get())
    tempNameVar.set(taskNameInput.get())
    savedNameVar.set(True)
    taskNameInput.delete(0, 'end')
    
def on_submit_task_desc():
    descVar.set(taskDescInput.get())
    tempDescVar.set(taskDescInput.get())
    taskDescInput.delete(0, 'end')
    
    
def on_submit_task_date():
    dateVar.set(taskDateInput.get())
    tempDateVar.set(taskDateInput.get())
    taskDateInput.delete(0, 'end')
    savedDateVar.set(True)


taskNameLabel = tk.Label(createTasksFrame, height=1, width=10, fg="#FFFFFF", bg="#617291", text="Task Name", font=("Rethink Sans",15))
taskNameLabel.place(x=300,y=350)
taskNameInput = tk.Entry(createTasksFrame, width=10, fg="#FFFFFF", bg="#081552", text="Task Name", font=("Rethink Sans",15),borderwidth=0, highlightthickness=0, justify="center")
taskNameInput.place(x=300,y=390)
taskNameButton = tk.Button(createTasksFrame, height=1,width=10, bg="#020E53", fg="#FFFFFF", text="Save", font=("Rethink Sans", 13),borderwidth=0, highlightthickness=0, command=on_submit_task_name)
taskNameButton.place(x=440,y=390)

taskDescLabel = tk.Label(createTasksFrame, height=1, width=13, fg="#FFFFFF", bg="#617291", text="Task Description", font=("Rethink Sans",15))
taskDescLabel.place(x=300,y=450)
taskDescInput = tk.Entry(createTasksFrame, width=10, fg="#FFFFFF", bg="#081552", text="Task Description", font=("Rethink Sans",15),borderwidth=0, highlightthickness=0, justify="center")
taskDescInput.place(x=300,y=490)
taskDescButton = tk.Button(createTasksFrame, height=1,width=10, bg="#020E53", fg="#FFFFFF", text="Save", font=("Rethink Sans", 13),borderwidth=0, highlightthickness=0, command=on_submit_task_desc)
taskDescButton.place(x=440,y=490)

taskDateLabel = tk.Label(createTasksFrame, height=1, width=8, fg="#FFFFFF", bg="#617291", text="Task Date", font=("Rethink Sans",15))
taskDateLabel.place(x=300,y=550)
taskDateInput = tk.Entry(createTasksFrame, width=10, fg="#FFFFFF", bg="#081552", text="Task Date", font=("Rethink Sans",15),borderwidth=0, highlightthickness=0, justify="center")
taskDateInput.place(x=300,y=590)
taskDateButton = tk.Button(createTasksFrame, height=1,width=10, bg="#020E53", fg="#FFFFFF", text="Save", font=("Rethink Sans", 13),borderwidth=0, highlightthickness=0, command=on_submit_task_date)
taskDateButton.place(x=440,y=590)

taskFinal = tk.Canvas(createTasksFrame, bg="#020E53", height=350,width=1132)
taskFinal.place(x=700,y=300)
filler = tk.Canvas(createTasksFrame, bg="#020E53", height=350,width=10, borderwidth=0, highlightthickness=0)
filler.place(x=1826,y=302)

nameFinalOne = tk.Label(taskFinal, text="Task Name: ", font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
nameFinalOne.place(x=5,y=5)
nameFinalTwo = tk.Label(taskFinal, textvariable=nameVar, font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
nameFinalTwo.place(x=120,y=5)

descFinalOne = tk.Label(taskFinal, text="Task Description: ", font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
descFinalOne.place(x=5,y=125)
descFinalTwo = tk.Label(taskFinal, textvariable=descVar, font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
descFinalTwo.place(x=175,y=125)

dateFinalOne = tk.Label(taskFinal, text="Task Date: ", font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
dateFinalOne.place(x=5,y=245)
dateFinalTwo = tk.Label(taskFinal, textvariable=dateVar, font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
dateFinalTwo.place(x=110,y=245)

amountOfTasksVar = IntVar()
amountOfTasksVar.set(0)
dataArray = [[]]

#// Final Submit Button Function
def on_click_final():
    
    db = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255),
                description TEXT,
                date VARCHAR(50)
            )
        """)
        insert_sql = "INSERT INTO tasks (name, description, date) VALUES (%s, %s, %s)"
        cursor.execute(insert_sql, (tempNameVar.get(), tempDescVar.get(), tempDateVar.get()))
        db.commit()
        cursor.close()
        print("Task saved to database")
        cursor = db.cursor()
        cursor.execute("SELECT id, name, description, date FROM tasks")
        rows = cursor.fetchall()
        cursor.close()

        global dataArray
        dataArray.clear()
        dataArray.append([]) 
        #// Repopulate scrolling frame
        try:
            for w in scrollingframe.winfo_children():
                w.destroy()
        except Exception:
            pass

        for row in rows:
            _, name, desc, date = row
            dataArray.append([name or "", desc or "", date or ""])
            idx = len(dataArray) - 1
            customtkinter.CTkButton(scrollingframe, text=name or "Unnamed", font=("Rethink Sans", 15), width=300, height=15, command=lambda i=idx: view_task_details(i)).pack(pady=5)

        print(f"Loaded {len(rows)} tasks from DB")
    except mysql.connector.Error as err:
        print("DB error:", err)
    finally:
        if db and db.is_connected():
            db.close()
    # Append to data array and create button in scrolling frame
    dataArray.append([tempNameVar.get(), tempDescVar.get(), tempDateVar.get()])
    task_index = len(dataArray) - 1
    customtkinter.CTkButton(scrollingframe, text=tempNameVar.get(), font=("Rethink Sans", 15), width=300, height=15, command=lambda idx=task_index: view_task_details(idx)).pack(pady=5)
    print(amountOfTasksVar.get())
    amountOfTasksVar.set(amountOfTasksVar.get()+1)
    nameVar.set("")
    descVar.set("")
    dateVar.set("")
    finalButton.config(state=DISABLED)
    mainFrame.after(1000, lambda: finalButton.config(state=NORMAL))
 

finalButton = tk.Button(createTasksFrame, bg="#020E53", fg="#FFFFFF", height=1,width=15,text="Submit", font=("Rethink Sans", 15), borderwidth=0,highlightthickness=0,command=on_click_final)
finalButton.place(x=700,y=675)

#// View Task Frame
viewTasksFrame = tk.Frame(mainFrame)
viewTasksFrame.place(relx=0,rely=0,relwidth=1,relheight=1)
imageBG = Label(viewTasksFrame, image = bg1)
imageBG.place(x=0,y=0)

bar2 = tk.Canvas(viewTasksFrame, bg="#6F7E8F",height=65, width=1744, highlightbackground="#000000")
bar2.place(x=88,y=2)
borderBackground = tk.Canvas(bar2, height=45,width=132,bg="#FFFFFF")
borderBackground.place(x=4,y=9)
homeButtonBackgroundTwo = tk.Canvas(bar2, height=47,width=134,bg="#081552", borderwidth=0, highlightthickness=0)
homeButtonBackgroundTwo.place(x=5,y=10)
homeButtonTwo = tk.Button(bar2, bg="#081552",height = 1, width=10, text="Home", fg="#FFFFFF", font=("Rethink Sans",17), command=home_button_click, borderwidth=0, highlightthickness=0)
homeButtonTwo.place(x=5,y=10)

scrollingframe = customtkinter.CTkScrollableFrame(viewTasksFrame, width=200, height=300)
scrollingframe.place(x=200, y=350)


taskView = tk.Canvas(viewTasksFrame, bg="#020E53", height=350,width=1132)
taskView.place(x=700,y=325)
filler = tk.Canvas(viewTasksFrame, bg="#020E53", height=350,width=10, borderwidth=0, highlightthickness=0)
filler.place(x=1826,y=327)
nameFinal = tk.Label(taskView, text="Task Name: ", font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
nameFinal.place(x=5,y=5)
descFinal = tk.Label(taskView, text="Task Description: ", font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
descFinal.place(x=5,y=125)
dateFinal = tk.Label(taskView, text="Task Date: ", font=("Rethink Sans",15),bg="#020E53",fg="#FFFFFF")
dateFinal.place(x=5,y=245)
current_task_index = IntVar()
current_task_index.set(0)

#// View Task Details Function
def view_task_details(task_index):
    current_task_index.set(task_index)
    
    if 0 <= task_index < len(dataArray): 
        nameFinal.config(text="Task Name: " + dataArray[task_index][0])
        descFinal.config(text="Task Description: " + dataArray[task_index][1])
        dateFinal.config(text="Task Date: " + dataArray[task_index][2])
    else:
        nameFinal.config(text="Task not found")
        descFinal.config(text="Task Description: ")
        dateFinal.config(text="Task Date: ")
#// Complete Task Function
def complete_task():
    task_index = current_task_index.get()
    if 0 <= task_index < len(dataArray):
        # Delete task from database
        task = dataArray[task_index]
        db = None
        try:
            db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
            cursor = db.cursor()
            delete_sql = "DELETE FROM tasks WHERE name=%s AND description=%s AND date=%s LIMIT 1"
            cursor.execute(delete_sql, (task[0], task[1], task[2]))
            db.commit()
            cursor.close()
            print("Deleted task from DB")
        except mysql.connector.Error as err:
            print("DB error:", err)
        finally:
            if db and db.is_connected():
                db.close()
        # Remove task from data array and update UI
        del dataArray[task_index]
        current_task_index.set(max(0, task_index - 1))
        for widget in scrollingframe.winfo_children():
            widget.destroy()
        for index, t in enumerate(dataArray):
            if len(t) > 0:
                customtkinter.CTkButton(scrollingframe, text=t[0], font=("Rethink Sans", 15), width=300, height=15, command=lambda idx=index: view_task_details(idx)).pack(pady=5)
        nameFinal.config(text="Task Name: ")
        descFinal.config(text="Task Description: ")
        dateFinal.config(text="Task Date: ")
        tokenVar.set(tokenVar.get()+1)
        db = None
        try:
            # Save tokens to database
            db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
            cursor = db.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS tokens (
                id INT PRIMARY KEY,
                amount INT NOT NULL
            )
            """)
            cursor.execute("SELECT amount FROM tokens WHERE id=1")
            row = cursor.fetchone()
            if row:
                cursor.execute("UPDATE tokens SET amount=%s WHERE id=1", (tokenVar.get(),))
            else:
                cursor.execute("INSERT INTO tokens (id, amount) VALUES (1, %s)", (tokenVar.get(),))
            db.commit()
            cursor.close()
        except mysql.connector.Error as err:
            print("DB error:", err)
        finally:
            if db and db.is_connected():
                db.close()
    else:
        nameFinal.config(text="No task selected")
        descFinal.config(text="Task Description: ")
        dateFinal.config(text="Task Date: ")

completeTaskButton = tk.Button(viewTasksFrame, bg="#020E53", fg="#FFFFFF", height=1,width=15,text="Complete Task", font=("Rethink Sans", 15), borderwidth=0,highlightthickness=0, command=complete_task)
completeTaskButton.place(x=700,y=700)

#// Rewards Frame
rewardsFrame = tk.Frame(mainFrame)
rewardsFrame.place(relx=0,rely=0,relwidth=1,relheight=1)
imageBG = Label(rewardsFrame, image = bg1)
imageBG.place(x=0,y=0)
bar3 = tk.Canvas(rewardsFrame, bg="#6F7E8F",height=65, width=1744, highlightbackground="#000000")
bar3.place(x=88,y=2)
borderBackground = tk.Canvas(bar3, height=45,width=132,bg="#FFFFFF")
borderBackground.place(x=4,y=9)
homeButtonBackgroundThree = tk.Canvas(bar3, height=47,width=134,bg="#081552", borderwidth=0, highlightthickness=0)
homeButtonBackgroundThree.place(x=5,y=10)
homeButtonThree = tk.Button(bar3, bg="#081552",height = 1, width=10, text="Home", fg="#FFFFFF", font=("Rethink Sans",17), command=home_button_click, borderwidth=0, highlightthickness=0)
homeButtonThree.place(x=5,y=10)

tokenVar = IntVar()
tokenVar.set(0)
#// Functions to Save and Load Tokens from Database
def _save_tokens_to_db():
    db = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tokens (
                id INT PRIMARY KEY,
                amount INT NOT NULL
            )
        """)
        cursor.execute(
            "INSERT INTO tokens (id, amount) VALUES (1, %s) ON DUPLICATE KEY UPDATE amount=%s",
            (tokenVar.get(), tokenVar.get())
        )
        db.commit()
        cursor.close()
    except mysql.connector.Error as e:
        print("DB error:", e)
    finally:
        if db and db.is_connected():
            db.close()

#// Functions to Save and Load Tokens from Database
def _load_tokens_from_db():
    db = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tokens (
                id INT PRIMARY KEY,
                amount INT NOT NULL
            )
        """)
        cursor.execute("SELECT amount FROM tokens WHERE id=1")
        row = cursor.fetchone()
        if row:
            tokenVar.set(row[0])
        else:
            cursor.execute("INSERT INTO tokens (id, amount) VALUES (1, %s)", (tokenVar.get(),))
            db.commit()
        cursor.close()
    except mysql.connector.Error as e:
        print("DB error:", e)
    finally:
        if db and db.is_connected():
            db.close()

_load_tokens_from_db()
tokenVar.trace_add("write", lambda *args: _save_tokens_to_db())

#// Rewards Frame Widgets
tokenLabel = tk.Label(rewardsFrame, text="Tokens:", height=1, width=9, bg="#6F7E8F", fg="#FFD000", font=("Rethink Sans", 23))
tokenLabel.place(x=1620,y=13)
tokenAmount = tk.Label(rewardsFrame, textvariable=tokenVar, height=1, width=3, bg="#6F7E8F", fg="#FFD000", font=("Rethink Sans", 23))
tokenAmount.place(x=1770,y=15)
tokenImageFile = PhotoImage(file="tokenImage.png")
tokenImageFile = tokenImageFile.subsample(10,10)
tokenImage = Label(rewardsFrame, image=tokenImageFile, width=50, height=50, bg="#6F7E8F", borderwidth=0, highlightthickness=0, fg="#6F7E8F")
tokenImage.place(x=1580,y=10)

slotMachineOne = tk.Canvas(rewardsFrame, bg="#6F7E8F", height=350,width=200, borderwidth=1, highlightthickness=1, highlightbackground="#081552")
slotMachineOne.place(x=600,y=200)
slotMachineTwo = tk.Canvas(rewardsFrame, bg="#6F7E8F", height=350,width=200, borderwidth=1, highlightthickness=1, highlightbackground="#081552")
slotMachineTwo.place(x=850,y=200)
slotMachineThree = tk.Canvas(rewardsFrame, bg="#6F7E8F", height=350,width=200, borderwidth=1, highlightthickness=1, highlightbackground="#081552")
slotMachineThree.place(x=1100,y=200)

appleImage = PhotoImage(file="appleImage.png")
appleImage = appleImage.subsample(4,4)
orangeImage = PhotoImage(file="orangeImage.png")
orangeImage = orangeImage.subsample(4,4)
lemonImage = PhotoImage(file="lemonImage.png")
lemonImage = lemonImage.subsample(4,4)
bananaImage = PhotoImage(file="bananaImage.png")
bananaImage = bananaImage.subsample(4,4)
strawberryImage = PhotoImage(file="strawberryImage.png")
strawberryImage = strawberryImage.subsample(4,4)

slotMachineLabelOne = tk.Label(slotMachineOne, image=appleImage, bg="#6F7E8F", borderwidth=0, highlightthickness=0)
slotMachineLabelOne.place(x=40,y=90)
slotMachineLabelTwo = tk.Label(slotMachineTwo, image=orangeImage, bg="#6F7E8F", borderwidth=0, highlightthickness=0)
slotMachineLabelTwo.place(x=40,y=90)
slotMachineLabelThree = tk.Label(slotMachineThree, image=lemonImage, bg="#6F7E8F", borderwidth=0, highlightthickness=0)
slotMachineLabelThree.place(x=40,y=90)

betAmountVar = IntVar()
betAmountVar.set(1)

betAmountLabel = tk.Label(rewardsFrame, height=1, width=12, fg="#FFFFFF", bg="#081552", text="Bet Amount:", font=("Rethink Sans",15), borderwidth=1, highlightthickness=1, highlightcolor="#FFFFFF")
betAmountLabel.place(x=600,y=600)
betAmountEntryBorder = tk.Canvas(rewardsFrame, height=30,width=70,bg="#FFFFFF")
betAmountEntryBorder.place(x=764,y=599)
betAmountEntry = tk.Entry(rewardsFrame, width=5, fg="#FFFFFF", bg="#081552", textvariable=betAmountVar, font=("Rethink Sans",17),borderwidth=0, highlightthickness=0, justify="center")
betAmountEntry.place(x=765,y=600)

#// Spin Slots Function
def spin_slots():
    if tokenVar.get()<=0:
        return
    if betAmountVar.get()>tokenVar.get():
        return
    slotOptions = [appleImage, orangeImage, lemonImage, bananaImage, strawberryImage]
    slot1Result = random.choice(slotOptions)
    slot2Result = random.choice(slotOptions)
    slot3Result = random.choice(slotOptions)
    slotMachineLabelOne.config(image=slot1Result)
    slotMachineLabelTwo.config(image=slot2Result)
    slotMachineLabelThree.config(image=slot3Result)
    if slot1Result == slot2Result == slot3Result:
        tokenVar.set(tokenVar.get() * 3)
    if slot1Result == slot2Result or slot2Result == slot3Result or slot1Result == slot3Result:
        tokenVar.set(tokenVar.get() * 2)
    tokenVar.set(tokenVar.get()-betAmountVar.get())

spinButtonBorder = tk.Canvas(rewardsFrame, height=67,width=192,bg="#FFFFFF")
spinButtonBorder.place(x=854,y=599)
spinButton = tk.Button(rewardsFrame, text="SPIN", bg="#020E53", fg="#FFFFFF", height=1,width=10, font=("Rethink Sans", 25), borderwidth=0,highlightthickness=0, command=spin_slots)
spinButton.place(x=855,y=600)

#// Raise Home Frame
root.tkraise()

#// Button Click Commands
def on_button_click_create():
    createTasksFrame.tkraise()
    mainFrame.title("Create Task")
    
#// Load tasks from DB
def on_button_click_view():
    viewTasksFrame.tkraise()
    mainFrame.title("View Tasks")
    # load tasks from DB
    db = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255),
                description TEXT,
                date VARCHAR(50)
            )
        """)
        cursor.execute("SELECT id, name, description, date FROM tasks")
        rows = cursor.fetchall()
        cursor.close()

        global dataArray
        dataArray.clear()
        dataArray.append([])  

        try:
            for w in scrollingframe.winfo_children():
                w.destroy()
        except Exception:
            pass

        for row in rows:
            _, name, desc, date = row
            dataArray.append([name or "", desc or "", date or ""])
            idx = len(dataArray) - 1
            customtkinter.CTkButton(scrollingframe, text=name or "Unnamed", font=("Rethink Sans", 15),
                                    width=300, height=15, command=lambda i=idx: view_task_details(i)).pack(pady=5)

        current_task_index.set(0)
    except mysql.connector.Error as err:
        print("DB error:", err)
    finally:
        if db and db.is_connected():
            db.close()
    
#// Raise Rewards Frame
def on_button_click_reward():
    rewardsFrame.tkraise()
    mainFrame.title("Rewards")

#// Raise Settings Frame
def on_button_click_settings():
   settingsFrame.tkraise()

#// Home Buttons on Main Frame
borderBackground = tk.Canvas(root, height=53,width=162,bg="#FFFFFF")
borderBackground.place(x=screen_width/2 - 686,y=499)
extraBackground = tk.Canvas(root, height=56,width=164,bg="#020E53")
extraBackground.place(x=screen_width/2 - 687,y=498)
createTasksButton = tk.Button(root,
                              text="Create Task",
                              font=("Rethink Sans",20),
                              fg="white",
                              bg="#020E53",
                              command=on_button_click_create,
                              borderwidth=0, 
                              highlightthickness=0)
createTasksButton.configure(height=1,width=10)
createTasksButton.place(x=screen_width/2 - 685,y=500)

#// View Tasks Button
borderBackground = tk.Canvas(root, height=53,width=162,bg="#FFFFFF")
borderBackground.place(x=screen_width/2 - 486,y=499)
extraBackground = tk.Canvas(root, height=56,width=164,bg="#020E53")
extraBackground.place(x=screen_width/2 - 487,y=498)
viewTasksButton = tk.Button(root,
                              text="View Tasks",
                              font=("Rethink Sans",20),
                              fg="white",
                              bg="#020E53",
                              command=on_button_click_view,
                              borderwidth=0, 
                              highlightthickness=0)
viewTasksButton.configure(height=1,width=10)
viewTasksButton.place(x=screen_width/2 - 485,y=500)

#// View Tasks Button
borderBackground = tk.Canvas(root, height=53,width=162,bg="#FFFFFF")
borderBackground.place(x=screen_width/2 - 286,y=499)
extraBackground = tk.Canvas(root, height=56,width=164,bg="#020E53")
extraBackground.place(x=screen_width/2 - 287,y=498)
rewardsButton = tk.Button(root,
                              text="Reward",
                              font=("Rethink Sans",20),
                              fg="white",
                              bg="#020E53",
                              command=on_button_click_reward,
                              borderwidth=0, 
                              highlightthickness=0)
rewardsButton.configure(height=1,width=10)
rewardsButton.place(x=screen_width/2 - 285,y=500)

#// Settings Button
borderBackground = tk.Canvas(root, height=53,width=162,bg="#FFFFFF")
borderBackground.place(x=1667,y=5)
extraBackground = tk.Canvas(root, height=56,width=164,bg="#020E53")
extraBackground.place(x=1666,y=4)
settingsButton = tk.Button(root,
                              text="Settings",
                              font=("Rethink Sans",20),
                              fg="white",
                              bg="#020E53",
                              command=on_button_click_settings,
                              borderwidth=0, 
                              highlightthickness=0)
settingsButton.configure(height=1,width=10)
settingsButton.place(x=1668,y=6)

#// Settings Frame
settingsFrame = tk.Frame(mainFrame, height=506, width=806)
settingsFrame.place(x=800,y=100)
settingsFrame.config(bg="#000000")

settingsFrameBorder = tk.Frame(settingsFrame, height=500, width=800)
settingsFrameBorder.place(x=2.5,y=2.5)
settingsFrameBorder.config(bg="#838da7")

#// Settings Frame Widgets
settingsBar = tk.Canvas(settingsFrameBorder,bg="#6F7E8F",height=60, width=1750, highlightbackground="#343842")
settingsBar.place(x=-5,y=-2)
settingsLabel = tk.Label(settingsBar,text="Settings", bg="#6F7E8F", fg="#FFFFFF", font=("Rethink Sans", 25))
settingsLabel.place(x=350,y=8)
exitButton = tk.Button(settingsFrame, text="X", bg="#7A0303", fg="#FFFFFF", height = 1, width=3, font=("Rethink Sans", 17),command=on_button_click_exit_settings, borderwidth=0, highlightthickness=0)
exitButton.place(x=755,y=9)

backgroundColorLabel = tk.Label(settingsFrameBorder, text="Background Color:", bg="#020E53", fg="#FFFFFF", font=("Rethink Sans", 21))
backgroundColorLabel.place(x=100,y=100)

#// Change Background Color Buttons
def change_background_to_blue():
    global bg1
    try:
        img = Image.open("GradientBackground.png").resize((screen_width, screen_height), Image.ANTIALIAS)
        new_bg = ImageTk.PhotoImage(img)
    except Exception:
        new_bg = PhotoImage(file="GradientBackground.png")
    bg1 = new_bg

    for frame in (root, createTasksFrame, viewTasksFrame, rewardsFrame, settingsFrame, taskView, taskFinal):
        for widget in frame.winfo_children():
            #// Update background images and colors
            try:
                if isinstance(widget, tk.Label) and widget.cget("image"):
                    widget.config(image=new_bg)
                    widget.image = new_bg  
                if isinstance(widget, (tk.Button, tk.Entry, tk.Canvas)):
                    if widget is bar1 or widget is bar2 or widget is bar3 or widget is settingsBar or widget is slotMachineOne or widget is slotMachineTwo or widget is slotMachineThree:
                        continue
                    try:
                        tokenImage.config(image=tokenImageFile)
                        tokenImage.image = tokenImageFile
                    except Exception:
                        pass
                    widget.config(bg="#020E53")
                if isinstance(widget, tk.Label):
                    if widget is tokenAmount or widget is tokenLabel or widget is tokenImage or widget is betAmountLabel:
                        continue
                    if widget is nameFinal or widget is descFinal or widget is dateFinal or widget is nameFinalOne or widget is nameFinalTwo or widget is descFinalOne or widget is descFinalTwo or widget is dateFinalOne or widget is dateFinalTwo or widget is betAmountLabel:
                        try:
                            if widget.cget("bg") == "#470101" or widget.cget("bg") == "#01470A" or widget.cget("bg") == "#2D0147":
                                widget.config(bg="#020E53")
                        except Exception:
                            widget.config(bg="#020E53")
                        continue
                    widget.config(bg="#617291")
            except Exception:
                pass
    exitButton.config(bg="#7A0303")
    betAmountLabel.config(bg="#020E53")
    homeButtonOne.config(bg="#081552")
    homeButtonTwo.config(bg="#081552") 
    homeButtonThree.config(bg="#081552")
    homeButtonBackgroundOne.config(bg="#081552")
    homeButtonBackgroundTwo.config(bg="#081552")
    homeButtonBackgroundThree.config(bg="#081552")

    #// Update preferred background color in database
    prefferredBackgroundColor = "blue"
    
    db = None
    cursor = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS preferredcolor (
                id INT AUTO_INCREMENT PRIMARY KEY,
                preferredcolor VARCHAR(50)
            )
        """)
        cursor.execute("SELECT preferredcolor FROM preferredcolor WHERE id=1")
        row = cursor.fetchone()
        if row:
            cursor.execute("UPDATE preferredcolor SET preferredcolor = %s WHERE id = 1", ("blue",))
        else:
            cursor.execute("INSERT INTO preferredcolor (id, preferredcolor) VALUES (1, %s)", ("blue",))
        db.commit()
    except mysql.connector.Error as e:
        print("DB error:", e)
    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()
    
#// Change Background Color to Red
def change_background_to_red():
    global bg1
    try:
        img = Image.open("Red Gradient.png").resize((screen_width, screen_height), Image.ANTIALIAS)
        new_bg = ImageTk.PhotoImage(img)
    except Exception:
        new_bg = PhotoImage(file="Red Gradient.png")
    bg1 = new_bg

    for frame in (root, createTasksFrame, viewTasksFrame, rewardsFrame, settingsFrame, taskView, taskFinal):
        for widget in frame.winfo_children():
            try:
                if isinstance(widget, tk.Label) and widget.cget("image"):
                    widget.config(image=new_bg)
                    widget.image = new_bg
                if isinstance(widget, (tk.Button, tk.Entry, tk.Canvas)):
                    if widget is bar1 or widget is bar2 or widget is bar3 or widget is settingsBar or widget is slotMachineOne or widget is slotMachineTwo or widget is slotMachineThree:
                        continue
                    try:
                        tokenImage.config(image=tokenImageFile)
                        tokenImage.image = tokenImageFile
                    except Exception:
                        pass
                    widget.config(bg="#470101")
                if isinstance(widget, tk.Label):
                    if widget is tokenAmount or widget is tokenLabel or widget is tokenImage or widget is betAmountLabel:
                        continue
                    if widget is nameFinal or widget is descFinal or widget is dateFinal or widget is nameFinalOne or widget is nameFinalTwo or widget is descFinalOne or widget is descFinalTwo or widget is dateFinalOne or widget is dateFinalTwo or widget is betAmountLabel:
                        try:
                            if widget.cget("bg") == "#020E53" or widget.cget("bg") == "#01470A" or widget.cget("bg") == "#2D0147":
                                widget.config(bg="#470101")
                        except Exception:
                            widget.config(bg="#470101")
                        continue
                    widget.config(bg="#bf4b4b")
            except Exception:
                pass
    exitButton.config(bg="#7A0303")
    betAmountLabel.config(bg="#470101")
    homeButtonOne.config(bg="#470101")
    homeButtonTwo.config(bg="#470101") 
    homeButtonThree.config(bg="#470101")
    homeButtonBackgroundOne.config(bg="#470101")
    homeButtonBackgroundTwo.config(bg="#470101")
    homeButtonBackgroundThree.config(bg="#470101")
    prefferredBackgroundColor = "red"
    
    db = None
    cursor = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS preferredcolor (
                id INT AUTO_INCREMENT PRIMARY KEY,
                preferredcolor VARCHAR(50)
            )
        """)
        cursor.execute("SELECT preferredcolor FROM preferredcolor WHERE id=1")
        row = cursor.fetchone()
        if row:
            cursor.execute("UPDATE preferredcolor SET preferredcolor = %s WHERE id = 1", ("red",))
        else:
            cursor.execute("INSERT INTO preferredcolor (id, preferredcolor) VALUES (1, %s)", ("red",))
        db.commit()
    except mysql.connector.Error as e:
        print("DB error:", e)
    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()

#// Change Background Color to Green
def change_background_to_green():
    global bg1
    try:
        img = Image.open("Green Gradient.png").resize((screen_width, screen_height), Image.ANTIALIAS)
        new_bg = ImageTk.PhotoImage(img)
    except Exception:
        new_bg = PhotoImage(file="Green Gradient.png")
    bg1 = new_bg

    for frame in (root, createTasksFrame, viewTasksFrame, rewardsFrame, settingsFrame, taskView, taskFinal):
        for widget in frame.winfo_children():
            try:
                if isinstance(widget, tk.Label) and widget.cget("image"):
                    widget.config(image=new_bg)
                    widget.image = new_bg
                if isinstance(widget, (tk.Button, tk.Entry, tk.Canvas)):
                    if widget is bar1 or widget is bar2 or widget is bar3 or widget is settingsBar or widget is slotMachineOne or widget is slotMachineTwo or widget is slotMachineThree:
                        continue
                    try:
                        tokenImage.config(image=tokenImageFile)
                        tokenImage.image = tokenImageFile
                    except Exception:
                        pass
                    widget.config(bg="#01470A")
                if isinstance(widget, tk.Label):
                    if widget is tokenAmount or widget is tokenLabel or widget is tokenImage or widget is betAmountLabel:
                        continue
                    if widget is nameFinal or widget is descFinal or widget is dateFinal or widget is nameFinalOne or widget is nameFinalTwo or widget is descFinalOne or widget is descFinalTwo or widget is dateFinalOne or widget is dateFinalTwo or widget is betAmountLabel:
                        try:
                            if widget.cget("bg") == "#020E53" or widget.cget("bg") == "#470101" or widget.cget("bg") == "#2D0147":
                                widget.config(bg="#01470A")
                        except Exception:
                            widget.config(bg="#01470A")
                        continue
                    widget.config(bg="#93bc82")
            except Exception:
                pass
    exitButton.config(bg="#7A0303")
    betAmountLabel.config(bg="#01470A")
    homeButtonOne.config(bg="#034703")
    homeButtonTwo.config(bg="#034703")
    homeButtonThree.config(bg="#034703")
    homeButtonBackgroundOne.config(bg="#01470A")
    homeButtonBackgroundTwo.config(bg="#01470A")
    homeButtonBackgroundThree.config(bg="#01470A")
    prefferredBackgroundColor = "green"
    
    db = None
    cursor = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS preferredcolor (
                id INT AUTO_INCREMENT PRIMARY KEY,
                preferredcolor VARCHAR(50)
            )
        """)
        cursor.execute("SELECT preferredcolor FROM preferredcolor WHERE id=1")
        row = cursor.fetchone()
        if row:
            cursor.execute("UPDATE preferredcolor SET preferredcolor = %s WHERE id = 1", ("green",))
        else:
            cursor.execute("INSERT INTO preferredcolor (id, preferredcolor) VALUES (1, %s)", ("green",))
        db.commit()
    except mysql.connector.Error as e:
        print("DB error:", e)
    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()

#// Change Background Color to Purple
def change_background_to_purple():
    global bg1
    try:
        img = Image.open("Purple Gradient.png").resize((screen_width, screen_height), Image.ANTIALIAS)
        new_bg = ImageTk.PhotoImage(img)
    except Exception:
        new_bg = PhotoImage(file="Purple Gradient.png")
    bg1 = new_bg

    for frame in (root, createTasksFrame, viewTasksFrame, rewardsFrame, settingsFrame, taskView, taskFinal):
        for widget in frame.winfo_children():
            try:
                if isinstance(widget, tk.Label) and widget.cget("image"):
                    widget.config(image=new_bg)
                    widget.image = new_bg
                if isinstance(widget, (tk.Button, tk.Entry, tk.Canvas)):
                    if widget is bar1 or widget is bar2 or widget is bar3 or widget is settingsBar or widget is slotMachineOne or widget is slotMachineTwo or widget is slotMachineThree:
                        continue
                    try:
                        tokenImage.config(image=tokenImageFile)
                        tokenImage.image = tokenImageFile
                    except Exception:
                        pass
                    widget.config(bg="#2D0147")
                if isinstance(widget, tk.Label):
                    if widget is tokenAmount or widget is tokenLabel or widget is tokenImage or widget is betAmountLabel:
                        continue
                    if widget is nameFinal or widget is descFinal or widget is dateFinal or widget is nameFinalOne or widget is nameFinalTwo or widget is descFinalOne or widget is descFinalTwo or widget is dateFinalOne or widget is dateFinalTwo or widget is betAmountLabel:
                        try:
                            if widget.cget("bg") == "#020E53" or widget.cget("bg") == "#01470A" or widget.cget("bg") == "#470101":
                                widget.config(bg="#2D0147")
                        except Exception:
                            widget.config(bg="#2D0147")
                        continue
                    widget.config(bg="#9d8dc8")
            except Exception:
                pass
    
    exitButton.config(bg="#7A0303")
    betAmountLabel.config(bg="#2D0147")
    homeButtonOne.config(bg="#2D0147")
    homeButtonTwo.config(bg="#2D0147")
    homeButtonThree.config(bg="#2D0147")
    homeButtonBackgroundOne.config(bg="#2D0147")
    homeButtonBackgroundTwo.config(bg="#2D0147")
    homeButtonBackgroundThree.config(bg="#2D0147")
    prefferredBackgroundColor = "purple"

    db = None
    cursor = None
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS preferredcolor (
                id INT AUTO_INCREMENT PRIMARY KEY,
                preferredcolor VARCHAR(50)
            )
        """)
        cursor.execute("SELECT preferredcolor FROM preferredcolor WHERE id=1")
        row = cursor.fetchone()
        if row:
            cursor.execute("UPDATE preferredcolor SET preferredcolor = %s WHERE id = 1", ("purple",))
        else:
            cursor.execute("INSERT INTO preferredcolor (id, preferredcolor) VALUES (1, %s)", ("purple",))
        db.commit()
    except mysql.connector.Error as e:
        print("DB error:", e)
    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()
    
#// Load Preferred Background Color Variable
preferredBackgroundColor = ""

#// Load Preferred Background Color from Database on Startup
db = None
cursor = None
try:
    db = mysql.connector.connect(host="localhost", user="root", password="0101", database="task_database")
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS preferredcolor (
            id INT AUTO_INCREMENT PRIMARY KEY,
            preferredcolor VARCHAR(50)
        )
    """)
    cursor.execute("SELECT preferredcolor FROM preferredcolor WHERE id=1")
    row = cursor.fetchone()
    if row:
        preferredBackgroundColor = row[0]
        if preferredBackgroundColor == "blue":
            change_background_to_blue()
        elif preferredBackgroundColor == "red":
            change_background_to_red()
        elif preferredBackgroundColor == "green":
            change_background_to_green()
        elif preferredBackgroundColor == "purple":
            change_background_to_purple()
except mysql.connector.Error as e:
    print("DB error:", e)
finally:
    if cursor:
        cursor.close()
    if db and db.is_connected():
        db.close()

#// Background Color Buttons
blueBackgroundButton = tk.Button(settingsFrameBorder, text="Blue", bg="#475769", fg="#FFFFFF", command=change_background_to_blue, height = 1, width=10, font=("Rethink Sans", 15), borderwidth=0, highlightthickness=0)
blueBackgroundButton.place(x=100,y=150)
redBackgroundButton = tk.Button(settingsFrameBorder, text="Red", bg="#7A0303", fg="#FFFFFF", command=change_background_to_red, height = 1, width=10, font=("Rethink Sans", 15), borderwidth=0, highlightthickness=0)
redBackgroundButton.place(x=218,y=150)
greenBackgroundButton = tk.Button(settingsFrameBorder, text="Green", bg="#034703", fg="#FFFFFF", command=change_background_to_green, height = 1, width=10, font=("Rethink Sans", 15), borderwidth=0, highlightthickness=0)
greenBackgroundButton.place(x=100,y=188)
purpleBackgroundButton = tk.Button(settingsFrameBorder, text="Purple", bg="#9971B6", fg="#FFFFFF", command=change_background_to_purple, height = 1, width=10, font=("Rethink Sans", 15), borderwidth=0, highlightthickness=0)
purpleBackgroundButton.place(x=218,y=188)

#// Change Font Label and Buttons
changeFontLabel = tk.Label(settingsFrameBorder, text="Font:", bg="#020E53", fg="#FFFFFF", font=("Rethink Sans", 20))
changeFontLabel.place(x=550,y=100)

#// Change Font Functions
def change_font_to_rethink_sans():
    for frame in (root, createTasksFrame, viewTasksFrame, rewardsFrame, settingsFrame, taskView, taskFinal):
        for widget in frame.winfo_children():
            try:
                if isinstance(widget, tk.Label):
                    widget.config(font=("Rethink Sans", widget.cget("font").split(" ")[-1]))
                if isinstance(widget, tk.Button):
                    widget.config(font=("Rethink Sans", widget.cget("font").split(" ")[-1]))
                if isinstance(widget, tk.Entry):
                    widget.config(font=("Rethink Sans", widget.cget("font").split(" ")[-1]))
            except Exception:
                pass

def change_font_to_gill_sans():
    for frame in (root, createTasksFrame, viewTasksFrame, rewardsFrame, settingsFrame, taskView, taskFinal):
        for widget in frame.winfo_children():
            try:
                if isinstance(widget, tk.Label):
                    widget.config(font=("Gill Sans", widget.cget("font").split(" ")[-1]))
                if isinstance(widget, tk.Button):
                    widget.config(font=("Gill Sans", widget.cget("font").split(" ")[-1]))
                if isinstance(widget, tk.Entry):
                    widget.config(font=("Gill Sans", widget.cget("font").split(" ")[-1]))
            except Exception:
                pass

def change_font_to_times_new_roman():
    for frame in (root, createTasksFrame, viewTasksFrame, rewardsFrame, settingsFrame, taskView, taskFinal):
        for widget in frame.winfo_children():
            try:
                if isinstance(widget, tk.Label):
                    widget.config(font=("Times New Roman", widget.cget("font").split(" ")[-1]))
                if isinstance(widget, tk.Button):
                    widget.config(font=("Times New Roman", widget.cget("font").split(" ")[-1]))
                if isinstance(widget, tk.Entry):
                    widget.config(font=("Times New Roman", widget.cget("font").split(" ")[-1]))
            except Exception:
                pass

#// Change Font Buttons
rethinkSansButton = tk.Button(settingsFrameBorder, text="Rethink Sans", bg="#020E53", fg="#FFFFFF", height = 1, width=15, font=("Rethink Sans", 14), borderwidth=0, highlightthickness=0, command=change_font_to_rethink_sans)
rethinkSansButton.place(x=500,y=150)
gillSansButton = tk.Button(settingsFrameBorder, text="Gill Sans", bg="#020E53", fg="#FFFFFF", height = 1, width=15, font=("Gill Sans", 15), borderwidth=0, highlightthickness=0, command=change_font_to_gill_sans)
gillSansButton.place(x=500,y=192)
timesNewRomanButton = tk.Button(settingsFrameBorder, text="Times New Roman", bg="#020E53", fg="#FFFFFF", height = 1, width=15, font=("Times New Roman", 15), borderwidth=0, highlightthickness=0,command=change_font_to_times_new_roman)
timesNewRomanButton.place(x=500,y=230)

#// Start with Home Frame Raised
root.tkraise()
root.mainloop()