class employee:
    def __init__(self):
        print("Employee created.")

    def __del__(self):
        print("Employee deleted.")

def create_obj():
    print("making object...")
    obj=employee()
    print("function end.")
    return obj

print("Program start.")
print("calling the create_obj function.")
obj=create_obj()
print("Program end.")
