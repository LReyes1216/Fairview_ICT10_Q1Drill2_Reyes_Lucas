from pyscript import display, document

#These will make the message when the button is clicked
def generate_message(e): #Indentation matters
    # Get values from input fields
    Name = document.getElementById("Name").value
    Age = document.getElementById("Age").value
    School = document.getElementById("School").value

    # Multiline strings using f-strings. The personal details will be inserted in the placeholders
    output =f'''👩👨 Student Profile 
\n \t | Name: {Name}
\n \t | Age: {Age} years old 
\n \t📚 School: {School}
\n \n \t📄 Notes:
   \n \t{Name} is currently {Age} years old and is studying at {School}. 
   \n \tThank you for using Skibs Inc.'s Profile Generator! 
   \n \tThis information was gathered through input fields and displayed using 
   \n \tmultiline strings in Python via PyScript.'''

# \n shows a new line and \t adds a tab space for better formatting

    document.getElementById("output").innerText = output
    # To preserve formatting in HTML, I replaced newlines with <br> and tabs with &emsp;