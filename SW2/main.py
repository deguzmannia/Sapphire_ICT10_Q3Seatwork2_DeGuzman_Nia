from pyscript import document

def check_team():
    registration = document.querySelector('input[name="registration"]:checked') #checks if registered or not
    clinic = document.querySelector('input[name="clinic_clearance"]:checked') #checks if clinic clearance is done
    grade = document.getElementById("grade").value #gets the selected grade ex. 7,8,9
    section = document.getElementById("section").value #gets the selected section ex. ERST
    result = document.getElementById("result") #shows the result message

    if registration is None or clinic is None:
        result.innerHTML = "❌ Please answer all yes/no questions."

    else:
        if registration.value == "yes" and clinic.value == "yes":

            if section == "emerald":
                team = "Green Hornets 🟢🐝"
            elif section == "topaz":
                team = "Yellow Tigers 🐯💛"
            elif section == "ruby":
                team = "Red Bulldogs 🐶🔴"
            elif section == "sapphire":
                team = "Blue Bears 🐻🔵"
            else:
                team = "Unknown Team"

            result.innerHTML = (
                f"🎉 Congratulations!<br>"
                f"You are part of the <b>{team}</b><br>"
                f"Grade {grade} – {section.title()}"
            )

        else:
            result.innerHTML = "❌ You are not eligible yet. Please complete all requirements."
