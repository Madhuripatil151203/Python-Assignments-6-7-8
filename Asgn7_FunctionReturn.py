def outer():
    def Inner():
        print("Inside Inner Function")

    return Inner    

result = outer()
result()
