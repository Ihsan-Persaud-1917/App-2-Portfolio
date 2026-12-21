import streamlit as st

st.set_page_config(layout='wide')

col_1, col_2 = st.columns(2)

with col_1:
    st.image('images/photo.png')
    
with col_2:
    st.title('Night of Requiem')
    content_1 = '''
    What does someone even write in this blurb box I wonder. 
    It is truly a subject worth thinking about as it appears that due to the rather unfortunate combination 
    of the timing of the advent of AI and my own entry into university as well as the subpar teaching quality of my
    university courses alongside their aggressive and churn heavy style of bombarding you with mindless 
    academic slop deliverables and underweighted assignments and overweighted exams, it seems I've caught myself
    in a triple bind between being a meat-proxy for AI, the stage of supposed higher education learning and the
    institution being mid. How truly a cosmic spite, lovely. Indeed, this is why I'm spending my Christmas
    vacation self-studying and hand-writing python.
    '''
    
    st.info(content_1)
    
content_2 = '''
Below you can find some of the apps I have built in Python. Feel free to contact me!
'''  
st.write(content_2)