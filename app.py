from flask import Flask, render_template, request
import phonenumbers
from phonenumbers import geocoder, carrier
from opencage.geocoder import OpenCageGeocode
import folium
import os
import csv
from datetime import datetime

app = Flask(__name__)


KEY = "6d6f969fd9024ac8afde957f0c86a5ba"
geocoder_api = OpenCageGeocode(KEY)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/track', methods=['GET', 'POST'])
def track():
    if request.method == 'POST':
        number = request.form['number']
        try:
            
            parsed_number = phonenumbers.parse(number)
            location = geocoder.description_for_number(parsed_number, "en")
            service_provider = carrier.name_for_number(parsed_number, "en")

           
            results = geocoder_api.geocode(location)
            lat = results[0]['geometry']['lat']
            lng = results[0]['geometry']['lng']

            
            map_obj = folium.Map(location=[lat, lng], zoom_start=9)
            folium.Marker([lat, lng], popup=location).add_to(map_obj)

            
            map_file = "mylocation.html"
            map_path = os.path.join("static", map_file)
            map_obj.save(map_path)

           
            data_file = "tracking_data.csv"
            file_exists = os.path.isfile(data_file)
            with open(data_file, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                if not file_exists:
                    writer.writerow(["Timestamp", "Phone Number", "Location", "Service Provider", "Latitude", "Longitude"])
                writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), number, location, service_provider, lat, lng])

            
            return render_template("track.html",
                                   number=number,
                                   location=location,
                                   service=service_provider,
                                   map_file=map_file)
        except Exception as e:
            return render_template("track.html", error="Invalid number or not trackable.")
    return render_template("track.html")

if __name__ == '__main__':
    app.run(debug=True)
