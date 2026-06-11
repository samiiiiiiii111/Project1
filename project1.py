MENU={
'RICE':40,'RAJMA':35,'ROTI':5,'SALAD':20,'JUICE':30   
}
print('WELCOME TO SHIBANI RESTAURANT')
print("RICE= Rs40\nRAJMA= Rs35\nROTI= Rs5\nSALAD=20\nJUICE= Rs30")
order_total=0
item1=input('Enter the item you want to order : ')
if item1 in MENU:
    order_total += MENU[item1]
    print(f'YOUR ORDER {item1} HAS BEEN ADDED')
else:
    print('PLEASE ORDER SOMETHING WE CAN SERVE')
another_order= input('ANYTHING ELSE YOU WANT TO ORDER? (YES/NO): ')
if another_order == 'YES':
    item2 =input('Enter the second item you want to order: ')
    order_total += MENU[item2]
    print(f'{another_order} has been added')
else:
    print('PLEASE ORDER SOMETING WE CAN SERVE')
print(f'YOU HAVE TO PAY Rs{order_total}')
print('THANK YOU')             
