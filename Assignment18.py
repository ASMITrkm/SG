'''BMI Calculator with Health Advice
 Input height and weight.
 Calculate BMI.
 Branch to:
o Underweight
o Normal
o Overweight
o Obese
 Give specific advice per category.'''

def cal_bmi(w,h):
    bmi=(w/(h**2))*10000
    print(bmi)
    if bmi<18.5:
        return f"Your BMI is {bmi:.2f}. You are underweight. Consider a balanced diet and consult a healthcare provider."
    elif 18.5<=bmi<25:
        return f"Your BMI is {bmi:.2f}. You have a normal weight. Keep up the good work!"
    elif 25<=bmi<30:
        return f"Your BMI is {bmi:.2f}. You are overweight. Consider a healthy diet and regular exercise."
    else:
        return f"Your BMI is {bmi:.2f}. You are obese. Please consult a healthcare provider for a personalized weight management plan."
    
weight=float(input("Enter your weight in kg:"))
height=float(input("Enter your height in meters:"))
print(cal_bmi(weight,height))