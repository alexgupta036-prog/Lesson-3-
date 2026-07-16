name = input("Enter your name: ")
gadget = input("Enter your favorite gadget: ")


agent_number = 101
speed_rating = 10
mission_count = 120
Height_m = 2.53
is_active = True

print("name", name, "type", type(name))
print("gadget", gadget, "type", type(gadget))
print("agent_number", agent_number, "type", type(agent_number))
print("speed_rating", speed_rating, "type", type(speed_rating))
print("mission_count", mission_count, "type", type(mission_count))
print("Height_m", Height_m, "type", type(Height_m))
print("is_active", is_active, "type", type(is_active))

agent_number_text = str(agent_number)
speed_rating_text = str(speed_rating)
mission_count_text = str(mission_count)
Height_m_text = str(Height_m)
status_text = str(is_active)

print("agent_number_text", agent_number_text, "type", type(agent_number_text))
print("speed_rating_text", speed_rating_text, "type", type(speed_rating_text))
print("mission_count_text", mission_count_text, "type", type(mission_count_text))
print("Height_m_text", Height_m_text, "type", type(Height_m_text))
print("status_text", status_text, "type", type(status_text))

first_three = name[0:3]
last_letter = name[-1]
code_name = first_three + last_letter
print("firstthreeletterswara",first_three)
print("lastletter",last_letter)
print("codename",code_name) 
reverse_gadget = gadget[::-1]
print("reverse_gadget", reverse_gadget)

badge_line_1 = "Agent Name: " + code_name.upper()
badge_line_2 = "ID: " + agent_number_text + " | Missions: " + mission_count_text
badge_line_3 = "Speed Rating: " + speed_rating_text + " | Active: " + status_text
badge_line_4 = "Secret Gadget code" + reverse_gadget.upper()

print("")
print("==sercet agent badge==")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("==================================")