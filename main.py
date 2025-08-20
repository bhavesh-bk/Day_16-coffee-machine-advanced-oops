from turtle import Turtle, Screen
#import prettytable
# tony = Turtle()
# print(tony)
# tony.shape('turtle')
# tony.color('brown1')
# tony.position()
# tony.forward(100)
# my_screen = Screen()
# print(my_screen.canvheight)
# my_screen.exitonclick()

from prettytable import PrettyTable

table = PrettyTable()

table.add_column('Pokemon Name' , ['Pikachu' , 'Growlith', 'Charizard', 'Gengar' , 'Gibble'])
table.add_column('Pokemon Type' , ['Electric' , 'Fire' , 'Fire' , 'Ghost' , 'Dragon'])

table.align = 'l'
print(table)