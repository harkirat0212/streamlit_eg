#from cryptography.fernet import Fernet
# key=Fernet.generate_key() #generate a key for encryption
# cipher = Fernet(key) #create a cipher suite using the key

# if x is not None:
#     file_data = x.read() #read the file data
#     encrypted_data = cipher.encrypt(file_data) #encrypt the file data
#     st.download_button("Download Encrypted File", data=encrypted_data, file_name="encrypted_file.enc") #download_button allows you to download a file from the app



#UI/FRONTEND- IT IS THE PART OF THE SOFTWARE THAT THE USER INTERACTS WITH.
#WE WILL USE STREAMLIT TO CREATE A SIMPLE UI
#STREAMLIT IS A PYTHON LIBRARY THAT ALLOWS YOU TO CREATE WEB APPS FOR MACHINE LEARNING AND DATA SCIENCE PROJECTS WITH EASE.

#pip install streamlit
#python -m pip install streamlit


#cmd to run the streamlit app
#streamlit run file_name.py
#or 
#python -m streamlit run file_name.py
import streamlit as st

# st.set_page_config(page_title="Mera app", page_icon="✈️", layout="wide")
st.set_page_config(page_title="Mera app", page_icon="✈️", layout="centered")

st.title("Mera pehla streamlit app")
html_code = """
<style>
.main-box {
    background-color: #f5f5f5;
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.2);
}

.title {
    color: #ff4b4b;
    font-size: 40px;
    font-weight: bold;
}

.text {
    color: #333;
    font-size: 20px;
    margin-top: 10px;
}

.btn {
    background-color: #ff4b4b;
    color: white;
    padding: 10px 20px;
    border-radius: 10px;
    display: inline-block;
    margin-top: 20px;
    font-size: 18px;
}
</style>

<div class="main-box">
    <div class="title">Welcome to Streamlit</div>
    <div class="text">This is simple HTML and CSS inside Streamlit.</div>
    <div class="btn">Custom Button</div>
</div>
"""
st.markdown(html_code, unsafe_allow_html=True) #unsafe_allow_html allows you to use html and css in the app
# st.header("Yeh header hai")
# st.subheader("Yeh subheader hai")
# st.text("Yeh ek simple text hai")
# st.markdown("Yeh markdown text hai") #markdown allows you to use markdown syntax to format your text
# st.write("Yeh write function hai") #write function allows you to write anything to the app, it can be a string, a number, a list, a dictionary, etc.
# st.latex(r'''a^2 + b^2 = c^2''') #latex allows you to write mathematical equations in the app
# st.code('print("Hello World")') #code allows you to write code in the app
# st.error("Yeh error hai") #error allows you to write in red color
# st.warning("Yeh warning hai") #warning allows you to write in yellow color
# st.info("Yeh info hai") #info allows you to write in blue color
# st.success("Yeh success hai") #success allows you to write in green color
# st.audio("aud.mp3") #audio allows you to play audio files in the app
# st.video("vid.mp4") #video allows you to play video files in the app
# st.image("image.png") #image allows you to display images in the app
# st.json({"name": "John", "age": 30, "city": "New York"}) #json allows you to display json data in the app
# st.table({"name": ["John", "Jane"], "age": [30, 40]}) #table allows you to display table data in the app
# st.camera_input("Take a picture") #camera_input allows you to take a picture using the camera and display it in the app
# x=st.file_uploader("Upload a file") #file_uploader allows you to upload a file


#Form

name=st.text_input("Enter your name") 
email=st.text_input("Enter your email",placeholder="eg z2M1W@example.com")
if "@" not in email:
    st.error("Please enter a valid email address")
password=st.text_input("Enter your password",type="password")
age=st.number_input("Enter your age",min_value=0,max_value=100)
dob=st.date_input("Enter your date of birth")
gender=st.radio("Select your gender",options=["Male","Female","Other"])

city=st.selectbox("Select your Country",options=["India","USA","UK","Australia"])
hobbies=st.multiselect("Select your hobbies",options=["Reading","Traveling","Cooking","Sports"],max_selections=3)

rating=st.slider("Rate our app",min_value=0,max_value=5,step=1)

review=st.text_area("Write your review")
confirm=st.checkbox("I confirm that the above information is correct")

btn=st.button("Submit")
if btn:
    if not name:
        st.error("Please enter your name")
    elif not email:
        st.error("Please enter your email")
    elif not password:
        st.error("Please enter your password")
    elif not age:
        st.error("Please enter your age")
    elif not dob:
        st.error("Please enter your date of birth")
    elif not confirm:
        st.error("Please confirm that the above information is correct")
    
    else:
        st.success("Thank you for submitting the form")
        st.write("Welcome", name)
        st.balloons()
        st.snow()
