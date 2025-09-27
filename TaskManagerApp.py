import functions
import FreeSimpleGUI as sg

label1=sg.Text("Type in to do")
input1=sg.InputText(tooltip="Enter Todo",key="todo")
add_button=sg.Button("Add")

window=sg.Window("My to do App",
                 layout=[[label1],[input1,add_button]],
                 font=("Arial",14))

while True:
    event,values=window.read()
    print(event)
    print(values)
    match event:
        case "Add":
            todos=functions.get_todos()
            new_todo=values['todo'] + "\n"   
            todos.append(new_todo)
            functions.write_todos(todos)
        case sg.WIN_CLOSED:
            break   

window.close()

