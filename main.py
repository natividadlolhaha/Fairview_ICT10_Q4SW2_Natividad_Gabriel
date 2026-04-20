from pyscript import document

class classmate:                                        #here to line 10 saves the info you fill into the box and introduces whatever value is in the box by using {self.name} and etc.
    def __init__(self, name, section, fav_subject):
        self.name = name
        self.section = section
        self.fav_subject = fav_subject

    def introduce(self):
        return f"Hi! I'm {self.name} from {self.section}. My favorite subject is {self.fav_subject}."

classmates = [                                       #here to line 20 is just the list of existing classmates
    classmate("Pain", "Ruby", "Math"),
    classmate("Riso", "Topaz", "English"),
    classmate("JV", "Topaz", "Science"),
    classmate("Vaughn", "Ruby", "Music"),
    classmate("Lance", "Ruby", "Math"),
    classmate("Gab", "Ruby", "None"),
    classmate("Au", "Ruby", "All of them")
]

def add_classmate(event=None):                              #here to line 37 checks if the fields are empty and clears the boxes after its done.
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    output = document.getElementById("output")

    if name == "" or section == "" or subject == "":
        output.innerHTML = "Please fill all fields first."
    else:
        classmates.append(classmate(name, section, subject))
        output.innerHTML = "Added!"

        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("subject").value = ""

def show(event=None):
    output = document.getElementById("output")

    text = "<b>Classmate List:</b><br>"

    for cm in classmates:                           #line 44-45 loops through all the classmates earlier to introduce them.
        text += cm.introduce() + "<br>"

    output.innerHTML = text