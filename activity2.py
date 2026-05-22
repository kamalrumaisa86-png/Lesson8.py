print("Enter a number for the Numerator: ")
numn = int(input())
print("Enter a number for the Denominator: ")
numd =int(input())

if numn%numd==0:
  print("\n" +str(numn)+ "is divisible by " +str(numd))
else:
  print("\n" +str(numn)+ "is not divisible by " +str(numd))