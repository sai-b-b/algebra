v1=int(input("Enter the variable 1 number: "))  # here we are taking input from the user for the first variable and converting it to an integer
v2=int(input("Enter the variable 2 number: "))  # here we are taking input from the user for the second variable and converting it to an integer

for p in range(-abs(v2),abs(v2)+1):             #here we are iterating through the range of values from -abs(v2) to abs(v2)+1
    if p==0:                                    # here we are checking if p is equal to 0, if it is we will skip the iteration and move to the next value of p
        continue                                # here we are skipping the iteration and moving to the next value of p
    if v2%p!=0:                                 # here we are checking if v2 is divisible by p, if not we will
        continue                                # here we are skipping the iteration and moving to the next value of p
    q=v2//p                                     # here we are calculating the value of q by dividing v2 by p
    if p+q==v1:                                 # here we are checking if the sum of p and q is equal to v1
     print(f"(x+{p})(x+{q})")
     break
