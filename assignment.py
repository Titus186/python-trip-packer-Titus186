temperature_f = 35
chance_of_rain = True
packing_list = []

if temperature_f > 32:
        packing_list.append("sunscreen")
        packing_list.append("sunglasses")
        if chance_of_rain:
            packing_list.append('umbrella')
if temperature_f <= 32 and temperature_f >= 0:
        packing_list.append("Hoodie")
        packing_list.append("Rain boots")

if temperature_f < 0:
  packing_list.append("Coat")

length = len(packing_list)
rain_text = 'rain' if chance_of_rain else 'no rain'
print(f"At{temperature_f}F with rain = {chance_of_rain}, I packed {length} items.")


