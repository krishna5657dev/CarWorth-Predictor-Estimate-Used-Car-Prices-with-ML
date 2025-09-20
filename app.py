import streamlit as st
import pickle
from PIL import Image

def main():
    st.title(":red[Vehicle Resale Value Prediction]")
    # Pregnency=st.text_input("Number of Pregnancies: ","Input")

    brand = st.selectbox("Select Car Brand: ",options=['Ambassador', 'Audi', 'BMW', 'Bentley', 'Chevrolet', 'Datsun', 'Fiat', 'Force',
    'Ford', 'Honda', 'Hyundai', 'ISUZU', 'Isuzu', 'Jaguar', 'Jeep', 'Lamborghini',
    'Land', 'Mahindra', 'Maruti', 'Mercedes-Benz', 'Mini', 'Mitsubishi', 'Nissan',
    'Porsche', 'Renault', 'Skoda', 'Smart', 'Tata', 'Toyota', 'Volkswagen', 'Volvo'])

    brand_num=['Ambassador', 'Audi', 'BMW', 'Bentley', 'Chevrolet', 'Datsun', 'Fiat', 'Force',
    'Ford', 'Honda', 'Hyundai', 'ISUZU', 'Isuzu', 'Jaguar', 'Jeep', 'Lamborghini',
    'Land', 'Mahindra', 'Maruti', 'Mercedes-Benz', 'Mini', 'Mitsubishi', 'Nissan',
    'Porsche', 'Renault', 'Skoda', 'Smart', 'Tata', 'Toyota', 'Volkswagen', 'Volvo']

    brand=brand_num.index(brand)



    location = st.selectbox("Select Your Location: ", options=['Ahmedabad','Bangalore','Chennai','Coimbatore','Delhi','Hyderabad'
    ,'Jaipur','Kochi','Kolkata','Mumbai','Pune'])
    loc=['Ahmedabad','Bangalore','Chennai','Coimbatore','Delhi','Hyderabad','Jaipur','Kochi','Kolkata','Mumbai','Pune']
    location=loc.index(location)


    year=st.text_input("Enter the Manufacturing Year: ")

    kilometer=st.text_input("Enter the Kilometer Driven: ")

    fuel_type=st.selectbox("Select the Fuel Type of vehicle: ", options=['CNG','Diesel','Electric','LPG','Petrol'])
    fuel=['CNG','Diesel','Electric','LPG','Petrol']
    fuel_type=fuel.index(fuel_type)

    transmission=st.selectbox("Transmission Type: ", options=['Automatic','Manual'])
    trans=['Automatic','Manual']
    transmission=trans.index(transmission)

    owner_type=st.selectbox("Owner Type: ", options=['First','Fourth & Above','Second','Third'])
    owner=['First','Fourth & Above','Second','Third']
    owner_type=owner.index(owner_type)

    mileage= st.text_input("Enter the Mileage: ")

    engine=st.text_input("Enter the CC of Engine:  ")

    power=st.text_input("Enter the power of vehicle: ")

    seats=st.text_input("Seating Capacity:  ")




    features=[location,year,kilometer,fuel_type,transmission,owner_type,mileage,engine,power,seats,brand]
    scaler=pickle.load(open('scaler_resale.sav','rb'))
    model=pickle.load(open('model_resale.sav','rb'))
    pred=st.button("Predict")

    if pred:
        result=model.predict(scaler.transform([features]))
        result=result.item()
        st.write(f":red[Your vehicles resale value is {result} Lakh Rupees]")


main()