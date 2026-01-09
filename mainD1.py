from pyscript import display


title= "Average Finder"
description= "Input your grades to determine your average!"

display(title, target="webtitle")
display(description, target="desc1")



from pyscript import document, display


def average_finder(e):
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)

    average = (num1 + num2) / 2
    output = document.getElementById("output1")

    if average >= 85:
        output.innerText = f"Passed\nAverage: {average:.2f}"
    else:
        output.innerText = f"Failed\nAverage: {average:.2f}"




