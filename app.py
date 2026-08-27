from dotenv import load_dotenv
load_dotenv()
import streamlit as st 
import os
import io 
import base64
from PIL import Image
import pdf2image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input,pdf,prompt):
    model=genai.GenerativeModel('gemini-2.5-flash')  
    response = model.generate_content([input,pdf_content[0],prompt])
    return response.text

def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
        ## Convert the pdf to image
        images=pdf2image.convert_from_bytes(uploaded_file.read())

        first_page=images[0]

        ## convert to bytes
        img_bytes_arr = io.BytesIO()
        first_page.save(img_bytes_arr,format="JPEG")
        img_bytes_arr=img_bytes_arr.getvalue()

        pdf_parts = [
            {
                "mime_type":"image/jpeg",
                "data":base64.b64encode(img_bytes_arr).decode() #encode to base64

            }
        ]
        return pdf_parts
    else:
        raise FileNotFoundError("No file uploaded")
    

## Streamlit app
st.set_page_config(page_title = "ATS RESUME EXPERT")
st.header("ATS Tracking System")
input_text = st.text_area("Job Description: ",key="input")
uploaded_file=st.file_uploader("Upload your resume in pdf format",type=["pdf"])

if uploaded_file is not None:
    st.write("PDF UPLOADED SUCCESSFULLY")

submit1 = st.button("Tell me about the resume")
submit2 = st.button("How can i improvise my skills")
submit3 = st.button("Percentage match")

input_prompt1 ="""
your are an experienced HR with Tech Experience in the field of Data Science,Full Stack, Web Development,
Big Data Egineer,DEVOPS,Data Analytics,your task is to review the provided resume against the job description for 
these profiles.
Please share your professional evaluation on wether the candidate's profile align with highlight the 
strenghts weaknesses of the applicant in relation to the specific job requirement. """ 

input_prompt3 ="""your are an ATS system (application tracking system) scanner with the deep understanding of Data Science,
Full Stack, Web Development,Big Data Egineer,DEVOPS,Data Analytics and deep ATS functionality,
your task is to evaluate the resume against the provided job description. 
give me the percentage of match if the resume matches job description. 
First the outcome should come as percentage and then keyword missing and last final thoughts."""

if submit1:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt1,pdf_content,input_text)
        st.subheader("The response is ")
        st.write(response)
    else:
        st.write("please upload the resume")

elif submit2:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt3,pdf_content,input_text)
        st.subheader("The response is ")
        st.write(response)
    else:
        st.write("please upload the resume")