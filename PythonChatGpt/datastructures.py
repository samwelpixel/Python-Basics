#Lists datastructures
fruits=["banana","mangoes", "oranges", "apples"]
fruits.sort
print(fruits)
fruits[1]="pinnaples"
print(f"I like eating {fruits[1]}")

#list is ordered
#it has indexes
#its changeable

#tuples datastructures
cars=("mercedes","bmw","Nissan","Subaru", "Subaru")
print(cars)
print(f"{cars[0]} are manufatured in Germany")

#turples are orderd
#it has indexes
#it allows duplicate values
#its unchangeable(you can never assign values)

#set datastructures
majina={"Erick","ivy","michael","mercy","mercy","Jeremy"}
majina.add("Antony")
print(majina)
#set are unodered
#set doesnt allow duplicate

#dictionary datastructures
staff={"Name":"Erick","Age":24,"Gender":"male"}
print(f"staff name is {staff['name']} age is {staff['age']}")
#dict have key value pairs