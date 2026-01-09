from pyscript import document, display
def adding_numbers(e=None):
    try:
        a = float(document.getElementById("input1").value)
        b = float(document.getElementById("input2").value)
    except:
        display("Enter two numbers brotein shake.", target="output1") #adds a warning to enter two numbers
        return

    if a < 0 or b < 0 or a > 100 or b > 100:
        display("Warning: scores must be 0–100.", target="output1")
        return
    
    document.getElementById("output1").innerHTML = "" #clears previous output

    avg = (a + b) / 3 #gets the average for the two numbers
    display(f"Average: {avg:.2f} — {'YOU PASSED. You da real score.' if avg>=50 else 'YOU FAILED. Get out of school brochacho.'}", target="output1")