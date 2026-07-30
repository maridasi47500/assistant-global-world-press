
mkdir templates 
python3 scaffold.py country name
python3 scaffold.py city name
python3 scaffold.py location name lat lon city_id:references country_id:references
python3 scaffold.py language name
python3 scaffold.py mycontact keywords name phone country_id:references location_id:references email language_id:references username password
python3 scaffold.py message mycontact1_id mycontact2_id content
python3 scaffold.py post mycontact_id:references title content
python3 scaffold.py comment post_id mycontact_id content
python3 scaffold.py news title url created_at
