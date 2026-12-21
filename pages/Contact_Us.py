import streamlit as st

st.header('Contact Us')

with st.form(key='email_forms'):
    user_email = st.text_input('Enter an email address')
    user_message = st.text_area('Enter your message')
    message = user_message + '\n' + user_email
    
    button = st.form_submit_button('Submit')
    
    if button:
        message = user_message + '\n' + user_email
        # send_email_function(message)