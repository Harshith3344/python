student_gradebook = { "Deva": 80, "Surya": 60,"Ragav": 85,"Harshith": 98,"Abhi":99}

minimum_value = max(student_gradebook)
print("bottom scorer of your class is: ", minimum_value)
value= student_gradebook.get(minimum_value)
print("minimum score is: ",value)

maximum_value = min(student_gradebook)
print("top scorer of your class is: ",maximum_value)
value1 = student_gradebook.get(maximum_value)
print("maximum value is: ", value1)



