# Import python packages
import streamlit as st
import pandas as pd
import numpy as np
from snowflake.snowpark.functions import col
import requests

cnx = st.connection("snowflake")


st.title("Customize Your Smoothie! 🥤")
st.write("Choose the fruits you want in your custom Smoothie!")

session = cnx.session()
my_dataframe = session.table("smoothies.public.fruit_options").select(col("FRUIT_Name"))
#st.dataframe(data=my_dataframe, use_container_width=True)

# user name box
name_on_order = st.text_input('Name on Smoothie')
st.write('The name on your Smoothie will be:', name_on_order)

ingredients_list = st.multiselect(
    "Choose up to 5 ingredients:",
    my_dataframe,
    max_selections = 5
)

if ingredients_list:
    # st.write(ingredients_list)
    # st.text(ingredients_list)

# Now we making a empty string for conver list to string because 
# order table has varchar he accept string not list ,is part of if
    ingredients_string = ''
    for fruit_chosen in ingredients_list:
        ingredients_string += fruit_chosen +' '
        st.subheader(fruit_chosen +'Nutrition Information')
    # print names on screen
    # request data from watemelon
        smoothiefroot_response = requests.get("https://my.smoothiefroot.com/api/fruit/"+ fruit_chosen)
    # make watermelon data in json format
    # st.text(smoothiefroot_response.json())
        sf_df = st.dataframe(data=smoothiefroot_response.json(), use_container_width=True)
        
        st.write(ingredients_string)
    # create sql insertito query
        my_insert_stmt = """ insert into smoothies.public.orders(ingredients, name_on_order)
                values ('""" + ingredients_string + """','""" + name_on_order + """')"""
     # print on screen
     # st.write(my_insert_stmt)
        time_to_insert=st.button("Submit order")
    
    # now transfer data to table
    if time_to_insert:
        session.sql(my_insert_stmt).collect()
        st.success('Your Smoothie is ordered, ' + name_on_order + '!', icon="🥤")


