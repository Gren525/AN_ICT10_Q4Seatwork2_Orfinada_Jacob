from pyscript import document 

classmates = []

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject
    
    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."
    
    def __str__(self):
        return f"<strong>Name:</strong> {self.name}<br><strong>Section:</strong> {self.section}<br><strong>Favorite Subject:</strong> {self.favorite_subject}"

def add_classmate(event): 
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    favorite_subject = document.getElementById("favorite_subject").value
    
    output_div = document.getElementById("output")
    
    if name and section and favorite_subject:
        classmate = Classmate(name, section, favorite_subject)
        classmates.append(classmate)
        
        output_div.innerHTML = f'<div class="classmate-item">{classmate.introduce()}</div>'
        
        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("favorite_subject").value = ""
    else:
        output_div.innerHTML = '<div class="classmate-item" style="color: #dc2626; border-color: #fca5a5;">Error! Please fill out all forms specified.</div>'

def show_list(event):
    output_div = document.getElementById("output")
    if len(classmates) == 0:
        output_div.innerHTML = '<div class="classmate-item" style="color: #6b7280;">No classmates added yet.</div>'
    else:
        output_div.innerHTML = ""
        for classmate in classmates:
            output_div.innerHTML += f'<div class="classmate-item">{str(classmate)}</div>'