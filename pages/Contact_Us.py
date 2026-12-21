import streamlit as st

st.header('Contact Us')

with st.form(key='email_forms'):
    user_email = st.text_input('Enter an email address')
    
    user_message = st.text_area('Enter your message')
    
    button = st.form_submit_button('Submit')
    
    if button:
        message = user_message + user_email
        print(button)
        print('I was pressed!')