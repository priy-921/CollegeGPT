import streamlit as st

st.title("CollegeGPT 🎓")
st.subheader("Your AI-Powered Study Assistant")

st.write("Upload your academic documents and ask questions!")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    st.success("PDF uploaded successfully!")

question = st.text_input("Ask your question")

if st.button("Submit"):
    if question:
        st.write("Your question:", question)
        st.info("RAG pipeline will be integrated here.")
        st.markdown("---")
st.write("Welcome to CollegeGPT!")
st.write("Learn smarter with AI-powered document search.")