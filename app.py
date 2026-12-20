import validators
import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import YoutubeLoader, WebBaseLoader

# Streamlit app config
st.set_page_config(page_title="LangChain: Summarize Text From YT or Website", page_icon="🦜")
st.title("🦜 LangChain: Summarize Text From YT or Website")
st.subheader("Summarize URL")

with st.sidebar:
    google_api_key=google_api_key = st.text_input("Google API key", value="", type="password")

generic_url = st.text_input("URL", label_visibility="collapsed", placeholder="Enter YouTube or Website URL")

prompt_template = """
Provide a summary of the following content in 300 words:
Content: {text}
"""
prompt = PromptTemplate(template=prompt_template, input_variables=["text"])

if st.button("Summarize the Content from YT or Website"):
    # Validate inputs
    if not google_api_key.strip() or not generic_url.strip():
        st.error("Please provide both the Google API key and a URL to get started.")
    elif not validators.url(generic_url):
        st.error("Please enter a valid URL (YouTube video or website).")
    else:
        try:
            with st.spinner("Waiting..."):
                # Initialize LLM only after verifying API key exists
                llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=google_api_key)

                # Load YouTube transcript or webpage text
                if "youtube.com" in generic_url or "youtu.be" in generic_url:
                    loader = YoutubeLoader.from_youtube_url(generic_url, add_video_info=False, language=["en", "en-IN", "en-US", "hi"],)
                else:
                    loader = WebBaseLoader(
                        web_paths=[generic_url],
                        verify_ssl=False,
                        header_template={
                            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
                        },
                    )
                docs = loader.load()

                # Summarize using LCEL
                combined_text = "\n\n".join(doc.page_content for doc in docs)
                chain = prompt | llm | StrOutputParser()
                output_summary = chain.invoke({"text": combined_text})

                st.success(output_summary)
        except Exception as e:
            st.exception(e)