# YouTube Video & Web Text Summarizer

A lightweight Streamlit web app that extracts transcripts from YouTube videos or readable text from webpages and generates clear summaries using **Google Gemini 2.5 Flash** and **LangChain (LCEL)**.

**Live Demo:** [YouTube Video & Web Text Summarizer](https://youtube-video-and-web-text-summarizer-d27kcf3j44fjwxzfhuqedw.streamlit.app/)

---

## What It Does

Instead of watching a long video or skimming a dense article, paste the URL into the app and get a structured summary in seconds. The pipeline automatically routes the link based on source type, pulls the underlying text, and passes it through a modern LangChain Expression Language (LCEL) chain (`prompt | llm | StrOutputParser`).

### Key Features

- **YouTube Transcript Summarization:** Loads captions via `YoutubeLoader` with English and Hindi language fallbacks so multilingual videos work smoothly.
- **Web Article Extraction:** Pulls clean page content directly from standard URLs using `UnstructuredURLLoader`.
- **Bring Your Own API Key:** Paste your own Google Gemini API key right in the app—no server-side keys stored or shared.
- **Fast, Modern Pipeline:** Built with `ChatGoogleGenerativeAI` (`gemini-2.5-flash`) and LCEL rather than deprecated legacy summarization chains.

---

## Tech Stack

- **Frontend:** Streamlit
- **Orchestration:** LangChain (`ChatPromptTemplate`, LCEL, `StrOutputParser`)
- **LLM:** Google Gemini (`gemini-2.5-flash`) via `langchain-google-genai`
- **Loaders:** `YoutubeLoader` (transcripts), `UnstructuredURLLoader` (webpages)

---

## How to Use

1. Create or copy a **Google Gemini API key** from [Google AI Studio](https://aistudio.google.com/).
2. Open the [live Streamlit app](https://youtube-video-and-web-text-summarizer-d27kcf3j44fjwxzfhuqedw.streamlit.app/).
3. Paste your Gemini API key into the key input field.
4. Paste a **YouTube video URL** or a **webpage URL**.
5. Run the summarizer to view the generated summary.


## Notes & Limitations

- YouTube videos must have captions/transcripts enabled for extraction to succeed.
- Websites that heavily rely on client-side JavaScript or block automated scraping may fail to load with `UnstructuredURLLoader`.

