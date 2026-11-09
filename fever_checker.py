def fever_checker(temperature):
      if temperature>=13.7 and temperature<35:
            print("Hypothermia Emergency")
      elif temperature>=35 and temperature<=36:
            print("Low")
      elif temperature>36 and temperature<=37.2:
                  print("Normal")
      elif temperature>=37.3 and temperature<=38:
                  print("Low grade fever")
      elif temperature>=38.1 and temperature<=39:
                  print("Fever")
      elif temperature>=39.1 and temperature<=40:
                        print("High Fever")
      elif temperature>40 and temperature<=46.5:
                        print("Very High Emergency")
      else:
             print("Invalid Temperature")
temperature=float(input("What is your current body temperature in celcius? "))
fever_checker(temperature)
                              
