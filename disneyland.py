print("Hello user This is the disneyland budget calc")
name = input("what is your name to")
print("hello" + " " + name)
print("Today I will ask you some questions about your trip ")
print(" then I will calculate how much Your trip will cost.")


num_of_ppl = int(input("How many people will attend this trip including yourself? "))
days = int(input("how many days will you spend at disneyland"))
nights = int(input("How many nights will you stay at your hotel"))

park_hopper = float(input("what is park hopper ticket price per person? "))
total_ticket_cost = park_hopper * num_of_ppl

food_cost_per = float(input("how much will 1 person spend on food each day? "))
total_food_cost = food_cost_per * num_of_ppl

souvenir_cost_per = float(input("how much will 1 person spend on souvenirs? "))
total_souvenir_cost = souvenir_cost_per * num_of_ppl

hotel_cost_per_night =float(input("How much does the selected hotel cost per night? "))
Hotel_rooms = float(input("How many hotels will you need?"))
Total_hotel_cost = nights * hotel_cost_per_night * Hotel_rooms

distance_disney = float(input("How many miles away do you live from Disney Land"))
vehichle_mpg = float(input("How many mpg does your vehichle get?"))
round_trip = distance_disney * 2
gas_price = float(input("What is the current price of gas per gallon?"))
gallons_needed = round_trip / vehichle_mpg
total_gas_cost = gallons_needed * gas_price
total_parking_cost = float(input("How much will you spend on parking per day?"))
final_trip_cost = total_ticket_cost + total_food_cost + total_souvenir_cost + Total_hotel_cost + total_gas_cost + total_parking_cost
cost_per_person = final_trip_cost / num_of_ppl
cost_per_day = final_trip_cost / days
trip_budget = input("What is your trip budget?")
budget_difference = float(trip_budget) - final_trip_cost
print("-----YOUR TRIP BUDGET-----")
print(name)
print(num_of_ppl, "people will attend this trip")
print(days, "days will be spent at disneyland")
print(nights, "nights will be spent at the hotel")
print(park_hopper, "is the park hopper ticket price per person")
print("the total ticket cost is", total_ticket_cost)
print("the total food cost is", total_food_cost)
print("the total souvenir cost is", total_souvenir_cost)
print("the total hotel cost is", Total_hotel_cost)
print(distance_disney, "is the distance from your home to disneyland")
print(round_trip, "is the total distance of your trip")
print(vehichle_mpg, "is your vehichle mpg")
print(gas_price, "is the current price of gas per gallon")
print(gallons_needed, "is the total gallons of gas needed for your trip")
print(total_gas_cost, "is the total cost of gas for your trip")
print(total_parking_cost, "is the total cost of parking for your trip")
print("the total cost of your trip is", final_trip_cost)
print("the cost per person is", cost_per_person)
print(cost_per_day, "is the cost for eachday of your trip")
print("your trip budget is", trip_budget)
print("the difference between your trip budget and your total trip cost is", budget_difference)
print("thank you for using my disneyland budget calc")
print("calc is short for calculator")
print("have a great trip!")





# topo 






# print("hello and welcome to my age calc")
# print("calc is short for calculator")
# print("i am going to ask you some questions today")
# print ("then i will calculate ur age :)")

# name = input("what is your name ")
# print("good morning" + " "+ name)

# birth_yr = input("what year were you born??? ")

# fav_food = input("what is your favorite food ")

# fav_hobby = input("what is your favorite hobby ")

# city = input("what city do you live in ")

# fav_song = input ("what is your favorite song ")

# fav_color = input("what is your favorite color ")

# age = 2026 - int(birth_yr)

# mm_alive = age * 12

# dd_alive = age * 365

# hrs_alive = age * 365 * 24

# min_alive = age * 365 * 24 * 60

# sec_alive = age * 365 *24 * 60 * 60


# print("-----YOUR PFP-----")
# print("you live in", city)
# print("your favorite food is", fav_food)
# print("you like ", fav_hobby)
# print("your favorite song is", fav_song)
# print("your favorite color is", fav_color)
# print("you have been alive")
# print(mm_alive, "months")
# print(dd_alive, "days")
# print(hrs_alive, "hours")
# print(min_alive, "minutes")
# print(sec_alive, "seconds")
# print("That is alot of time")
# print("thanks for using my age calc")
# print("calc is short for calculator")




#comment 2


# """
# this is a function that will take user input
# """

# print("am class today") 

# number_0f_students = 21
# highest_temp = 90.3
# fav_song = "rubberz by fenix flexin"
# print(fav_song)

# first_num = 20
# second_num = 67
# sum= first_num + second_num
# print(sum)

# first_name = "topo" 
# last_name = "palma"
# full_name = first_name + " " + last_name
# print(full_name)

# name = input("what is your name")# print("hello" + name)