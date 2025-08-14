online_stock={
"soya pieces":10,
"sugar":50,
"babgum":20,
"candle":70,
"salt":40,
"tomato":10,
"rice":30,
"beans":9,
"beaf":0,
"maize":0,
"oil":1,
"soyabeans":34,
"eggs":5,
"onions":2,
"lotion":3,

}

online_stock["torch"]=56

online_stock["beans"]=200

new_quantity={}
for iterm,quantity in online_stock.items():
    if quantity > 0:
        new_quantity[iterm]=quantity
    print(new_quantity)

#for iterms in online_stock.keys():
   #if iterms in online_stock:
        #print(iterms)


#for quantity in online_stock.values():
 #   if quantity in online_stock:
#
 #        print(quantity)

#for iterm,quantity in online_stock.items():
 #   if quantity > 5:
        
  #      print(f'{iterm}: {quantity}')

   #     total=sum(online_stock.values())


#print(f'The total is: {total}') 





       

       
        
































