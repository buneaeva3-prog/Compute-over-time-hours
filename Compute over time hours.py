#Compute over time hours

def computepay(hours, rate):
    if hours <= 40:
        pay = hours * rate
    else:
        overtime_hours = hours - 40
        pay = (40 * rate) + (overtime_hours * rate * 1.5)
    return pay

for name in ("James", "Judy", "John"):
    hrs = float(input(f'{name} please enter your weekly hours? '))
    rt = float(input('and your Pay Rate? '))
    
    print("Hours Entered:", hrs)
    print("Rate Entered:", rt)
    print(f"{name} receives ${computepay(hrs, rt):.2f}")
    
print("all done")
