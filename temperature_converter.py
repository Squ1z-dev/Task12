def celsium_to_ferenheit(celsium):
    return celsium * 1.8 + 32
def ferenheit_to_celsium(ferenheit):
    return (ferenheit-32)/1.8

print("""Виберіть дію:
>>>>>>>>1-перевести з цельсію в ференгейт
>>>>>>>>2-перевести з ференгейт в цельсій""")
choice = int(input("Enter num=> "))
if choice == 1:
    temp = int(input("Введіть температуру в цельсію=> "))
    result = celsium_to_ferenheit(temp)
    print(f"{temp}C = {result}F ")
elif choice == 2:
    temp = int(input("Введіть температуру в ференгейт=> "))
    result = ferenheit_to_celsium(temp)
    print(f"{temp}F = {result}C ")
else:
    print("Something went wrong! Enter 1 or 2")

