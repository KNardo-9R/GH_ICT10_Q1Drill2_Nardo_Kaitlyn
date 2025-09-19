from pyscript import display, document

def generatemessage(e):
    document.getElementById('output').innerHTML = " "

    name_string = document.getElementById('name').value
    age_string = document.getElementById('age').value
    school_string = document.getElementById('school').value

    clickresult = f"""
    (‾◡◝)  STUDENT PROFILE
    Name: {name_string}
    Age: {age_string}
    School: {school_string}

                ✍️(◔◡◔)NOTES: 
        \\{name_string}\\ is {age_string} and studies at {school_string}! This information was gathered
        through this site's input fields and shown using a multiline string. 

    """

    display(clickresult, target='output')

