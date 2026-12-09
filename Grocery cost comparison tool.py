print("=== GROCERY COST COMPARISON TOOL ===")


rice_price = 12            
milk_price = 4             
fruit_price = 8            
number_of_baskets = 2      
family_members = 4

cost_per_person = (((rice_price +milk_price + fruit_price) * number_of_baskets) / family_members)
print("Cost per person :", cost_per_person)

total_items = int(input("Enter the number of grocery items : "))
people = int(input("Enter the number of people sharing them :"))
set(str(people))

divide_equally = total_items // people
set(str(divide_equally))
left_over = total_items % people
set(str(left_over))
if left_over == 0:
    print ("No left over")
    print(divide_equally,"items divide equally among", people)
else:
    print("")
    print("Items divided equally are : ", divide_equally )
    print("Leftover :", left_over)
    
    
   


    

weekly_average = 72.5      
store_a_average = 70       
store_b_average = 75       
store_c_average = 80 

if store_a_average < store_b_average < store_c_average :
    verdict = "cheaper than all three stores"
elif store_c_average > store_b_average > store_a_average:
    verdict = "more expensive than all three stores"
else:
    verdict = "somewhere in between the three stores"

print("\n=== SUMMARY ===")                                  
print("Cost per person this week:", cost_per_person)        
print("Weekly average           :", weekly_average)          
print("Verdict                  :", verdict)
