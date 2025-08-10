from dotenv import load_dotenv
load_dotenv() ##load all the environment variables

import streamlit as st
import os
import sqlite3

import google.generativeai as genai

#import google.generativeai as genai

#genai.configure(api_key="YOUR_API_KEY")

#models = genai.list_models()
#for m in models:
 #   print(m.name)


##configure our api key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#function to load google gemini model and provide sql query as response
def get_gemini_response(question,prompt):
    model=genai.GenerativeModel('models/gemini-1.5-pro-latest')
    #model = genai.GenerativeModel(model_name='gemini-pro')
    response=model.generate_content([prompt[0],question])
    return response.text
    #return response.text.strip()

#function to retrieve query from the sql database 
def read_sql_query(sql,db):
    conn=sqlite3.connect(db)
    cur=conn.cursor()
    cur.execute(sql)
    rows=cur.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows


##define your prompt
prompt=[
    """
    Yor are an expert in converting English questions to SQL query!
    The SQL database has the name STUDENT and has the following columns -NAME, CLASS,
    SECTION and MARKS \n\nFor example,\nExampple 1 - How many entries of records are present?,
    the SQL command will be somethinfg like this SELECT COUNT(*) FROM STUDENT ;
    \nExample 2 - Tell me all the students studying in Data Science class?,
    the SQL command will be something like this SELECT * FROM STUDENT 
    where CLASS="Data Science";
    also the sql code should not have ''' in beginning or end and sql word in the output

    """
]


##streamlit app

st.set_page_config(page_title="I can Retrieve Any SQL query")
st.header("Gemini App To Retrieve SQL Data")

question=st.text_input("Input: ",key="input")
submit=st.button("ask the question")

def clean_sql_response(response):
    # Remove triple backticks and 'sql' keyword if present
    return response.replace("```sql", "").replace("```", "").strip()


#if submit is clicked
if submit:
    response=get_gemini_response(question,prompt)
    print(response)

    cleaned_response = clean_sql_response(response)
    print(cleaned_response)

    #st.text(f"Generated SQL Query:\n{response}")
    data=read_sql_query(response,"student.db")
    st.subheader("The Response is")
    for row in data:
        print(row)
        st.write(row)