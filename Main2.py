import matplotlib.pyplot as plt
import numpy as np
Student_Names=["Kingsley","Moxie","Liam","Riley","Stacy","Annabel","Miachel","Roy","Jaxson","Connor"]
Studnet_Grades=[10,8,9,10,8,10,9,8,10,10]
def line_chart():
    plt.plot(Student_Names,Studnet_Grades)
    plt.title("Student Grades")
    plt.xlabel("Student_Names")
    plt.ylabel("Student_Grades")
    plt.ylim(0,10)
    plt.xticks(rotation=45)
    plt.show()
def bar_chart():
    plt.bar(Student_Names,Studnet_Grades)
    plt.title("Student Grades")
    plt.xlabel("Student_Names")
    plt.ylabel("Student_Grades")
    plt.xticks(rotation=45)
    plt.show()
bar_chart()