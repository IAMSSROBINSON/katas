def count_veg(list, type):
    total = 0
    
    for dictionary in list:
        if type == dictionary['type']:
            total += dictionary['quantity']
            
    return total
        
    
    
    
    
print(count_veg([
  {"name": "Parsnip", "type": "root", "quantity": 4},
  {"name": "Broccoli", "type": "brassica", "quantity": 1},
  {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Runner beans", "type": "legume", "quantity": 8}
], "root"))