import streamlit as st
from groq import groq
st.set_page_config(page_title="ai_interview_assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by")
role=st.selectbox("job role",["python developer","java developer","data analyst","full stack developer"])
key=st.secrets("GROQ_API_KEY")
client=groq(api_key=key)
prompt="generate 5 interview questions for the role of"+role
if st .button("generate response"):
  response=client.chat.completion.creat(
    model="openai-0ss-120b",
    messages=[{"role":"system","content":"you are a 10 years experienced technical interviewer"},
              {"role":"user","content":prompt}],temperature=0.7)
  output=response.choice[0],message.content
  st.write(output)

