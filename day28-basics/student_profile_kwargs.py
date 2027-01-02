def show_profile(**details):
    for key,value in details.items():
        print(key,":",value)
show_profile(Name="Kam",Age=34,Course="Bcom")
show_profile(Name="Lin",Age=55,Course="Phd",phone=90876554)