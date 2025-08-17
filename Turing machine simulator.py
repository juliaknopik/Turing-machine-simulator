from tkinter import *
import tkinter as tk
import tkinter.font as font
from tkinter.ttk import *
import threading
import sys
import os

class App:
    def __init__(self, master):

         self.master = master
         self.frame = tk.Frame(self.master).pack(side=BOTTOM)
         self.string_variable = tk.StringVar(self.master)
         self.labelEntry = tk.Label(self.master, font=("Georgia", 14), bg='#d1d1d1', text="Word:")
         self.labelEntry.pack()
         self.entry = tk.Entry(self.master, width = 20, bg='#dbdbdb', font=("Georgia", 20))
         self.entry.pack(side=TOP, expand=True,pady=10)     
         self.labelInstruction = tk.Label(self.master, font=("Georgia", 14), bg='#d1d1d1', text="Instruction:")
         self.labelInstruction.pack()
         self.inputInstruction = tk.Text(self.master, height = 10, width = 25 , bg='#dbdbdb', font=("Georgia", 13))
         self.inputInstruction.pack(side=TOP, expand=True, pady=5)
         self.accept = tk.Button(self.master, text="Accept", bg='#dbdbdb', font=("Georgia", 13), command = self.start)
         self.accept.pack(side=TOP, expand=True, pady=5)
         self.label = tk.Label(self.master, font=("Georgia", 20), bg='#d1d1d1', text="..................")
         self.label.pack(side=TOP, expand=True, pady=5)
         self.decision = tk.Label(self.master, font=("Georgia", 20), bg='#d1d1d1', text="")
         self.decision.pack(side=TOP, expand=True, pady=5)
         self.step_button = tk.Button(self.master, text="Next step", bg='#dbdbdb', font=("Century Schoolbook", 13), command=self.step)
         self.step_button.pack(side=TOP, expand=True, pady=5)
         self.reset = tk.Button(self.master, text="Restart", bg='#dbdbdb', font=("Georgia", 13), command= self.reset)
         self.reset.pack(side=TOP, expand=True, pady=5)

         self.position = 0
         self.list2 = []
         self.tab = []
         self.code = []
         self.actualStatus = "q0"

    def setOutput(self):
        self.label.config(text=self.tab)
        
    def reset(self):
        python = sys.executable
        os.execl(python, python, * sys.argv)
        
    def start(self):
        self.string_variable = self.inputInstruction.get("1.0",END)

        #len of instruction
        self.iLenght = len(self.string_variable)
        self.list = []  
        self.e = 0
        self.emptyIndex = 0
        self.empty = []

        while self.e < self.iLenght:
            
            if self.string_variable[self.e] == "\n":
                self.empty.append(self.e)
            self.e = self.e + 1

        self.variable = []
        self.i = 0

        while self.i < self.iLenght:
            
            #if index is not index of empty 
            if self.i not in self.empty:
                self.variable.append(self.string_variable[self.i])
                
            else:
                self.variable2 = "".join(self.variable)
                self.list.append(self.variable2)
                self.variable = []
               
            self.i = self.i + 1
        print(self.list)
        
        self.list2 = []
        
        for i in self.list:
            self.list2.append(i.split(","))

        self.signFromTape = [] 
        self.signOnTape = []
        self.currentStatus = []
        self.newStatus = []
        self.move = []

        for i in range(len(self.list2)):
            self.signFromTape.append(self.list2[i][0])
            self.currentStatus.append(self.list2[i][1])
            self.signOnTape.append(self.list2[i][2])
            self.newStatus.append(self.list2[i][3])
            self.move.append(self.list2[i][4])


        self.actualStatus = "q0"
        self.position = 0

        self.code = self.entry.get()
        for i in self.code:
            self.tab.append(i)
  
    
    def step(self):
        
        global tab

        for i in range(len(self.list2)):
           if self.signFromTape[i] == self.tab[self.position] and self.currentStatus[i] == self.actualStatus:
               self.actualSign = ""
               if self.position < len(self.tab):
                    self.tab[self.position]=self.signOnTape[i]
                    self.actualStatus = self.newStatus[i]
                    if self.newStatus[i] == "qa":
                        self.decision.config(text="ACCEPTED", fg="green")
                    elif self.newStatus[i] == "qr":
                        self.decision.config(text="REJECTED", fg="red")
                    if self.move[i] == "R":
                        if self.position < len(self.tab)-1:
                            self.position = self.position + 1
                            break
                        else:
                            #adding an empty word 
                            self.tab.append("_")
                            self.position = self.position + 1
                            continue  
                    elif self.move[i] == "S":
                        self.position = self.position
                    elif self.move[i] == "L":
                        if self.position > 0:
                            self.position = self.position - 1
                            break
                        else:
                            print(self.position, "out of range")
                            break
                                  
        self.setOutput()    
       
def main():
    
    root = tk.Tk()
    app = App(root)
    root.title("Turing machine simulator")
    root.geometry("450x600")
    root.configure(bg='#d1d1d1')
    root.mainloop()

if __name__ == '__main__':
    main()
