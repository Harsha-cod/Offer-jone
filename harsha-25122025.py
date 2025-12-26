import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
start_time = time.time()

 #storing in a list 
all_mobiles=[]
    
for page in range(1,24):
    #get the data from the website
    html_text = requests.get(f"https://www.flipkart.com/search?q=mobile&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={page}" ).text
    #get data to the html tags and text
    souap = BeautifulSoup ( html_text, 'lxml' )
   
    #cards for the mobiles
    mobiles = souap.find_all( 'div', class_ = 'nZIRY7' )

    #name and price of the mobile
    for mobile in mobiles:
        mobile_name = mobile.find ( 'div', class_='RG5Slk').get_text(strip=True)
        mobile_price = mobile.find('div', class_='hZ3P6w DeU9vF').get_text(strip=True)
    
        #details list of the ram/rom, disply, camera, battery 
        details = mobile.find_all('li', class_='DTBslk')
        mobile_ram = details[0].get_text( strip= True)
        mobile_display = details[1].get_text( strip= True )
        mobile_cam = details[2].get_text( strip= True )
        mobile_battery = details[3].get_text( strip= True )
    
        all_mobiles.append({
            "mobile_name" : mobile_name,
            "price" :mobile_price,
            "RAM/ROM" : mobile_ram,
            "display": mobile_display,
            "camera" : mobile_cam,
            "battery" : mobile_battery,
        })

                           
df = pd.DataFrame(all_mobiles)

df.to_excel("realme_mobiles.xlsx",sheet_name="sheet1",index=False)
end_time = time.time()
print (end_time - start_time, "sec")
print ("data has exported")
          
                           
                           
                           
        
   



    


