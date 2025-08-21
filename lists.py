
fruits=[]
n_fuits=()

fruits = input("Enter the names of fruits (comma-separated): ").strip().lower().split(',')
n_fruits = list(map(int, input("Enter the corresponding stock amounts (comma-separated): ").strip().split(',')))



print(f"fruits\t\tnumber\n.......\t\t.......")

print(F"{fruits[0]}\t\t{n_fruits[0]}")

print(f"{fruits[1]}\t\t{n_fruits[1]}")

print(f"{fruits[2]}\t\t{n_fruits[2]}")

order=input("what kind of fruit you want:") .strip() .lower()
order_lower =order.lower
if order in fruits :
  idx= fruits.index(order)
  num=n_fruits[idx]

  print(f"{order} is in stock  and num is : {num}")

  qn=input(" what du yoou wqant to  purchase {order} (y/n)")
  if qn == "y" :
     qnt= int(input(" how many :"))
                   
     if num>= qnt >=1 :
             print(f"{qnt} muber of {order } purchased")
             new_qnt=num-qnt
             fruits [idx] = new_qnt
             print(f" the new stock of apple is :{new_qnt }")
     else :
           
             print ("invalid quantity")
  else :  
              print ("thank you for checking : purchase next time")
else :
        print(f"{order} is out of stock")

  

                                                                                       
