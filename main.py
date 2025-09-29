from pyscript import display, document

def generate_message(e):
    name = document.getElementById('name').value
    age = document.getElementById('age').value
    school = document.getElementById('school').value

    student_name = {name}   
    student_age = {age}      
    student_school = {school}
    display(f' Welcome to your account, {name}.')
    display(f'{name} is currently {age} years old studying in {school}', target='output')
    