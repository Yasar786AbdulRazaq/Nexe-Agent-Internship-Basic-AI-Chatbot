import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# 1. Page Configuration (Premium Theme)
st.set_page_config(
    page_title="Nova AI - Intelligent Assistant",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

load_dotenv()

# Custom CSS for ChatGPT-like elegant look
st.markdown("""
    <style>
    /* Main Background & Fonts */
    .main {
        background-color: #f9fafb;
    }
    html, body, [data-testid="stSidebarView"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* App Title Styling */
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1e293b;
        text-align: center;
        margin-bottom: 5px;
    }
    .subtitle {
        font-size: 1rem;
        color: #64748b;
        text-align: center;
        margin-bottom: 30px;
    }
    
    /* Custom Footer */
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: transparent;
        color: #94a3b8;
        text-align: center;
        font-size: 0.8rem;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Setup Groq Client Safely (Apni secure Key variables se uthayen)
# Note: Security ke liye key ko secrets mein rakhna behtar hai, par local testing ke liye aap use kar sakte hain.
groq_api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY") 

# 3. Main Header UI
st.markdown('<div class="main-title">🤖 Nova AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Your premium AI companion powered by Groq & Llama 3.3.</div>', unsafe_allow_html=True)

# 4. Initialize Session State for Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am Nova. How can I help you today?"}
    ]

# 5. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. User Input & Error Handling
if prompt := st.chat_input("Ask Nova anything..."):
    # Render user message instantly
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate Assistant Response
    with st.chat_message("assistant"):
        if not groq_api_key:
            error_msg = "⚠️ **API Key Missing:** Please configure your `GROQ_API_KEY` to activate the chatbot."
            st.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})
        else:
            with st.spinner("Nova is thinking..."):
                try:
                    # Initialize Groq client instead of OpenAI
                    client = Groq(api_key=groq_api_key)
                    
                    response = client.chat.completions.create(
                        model="llama-3.3-70b-versatile", # Super fast and highly accurate model
                        messages=[
                            {"role": m["role"], "content": m["content"]}
                            for m in st.session_state.messages
                        ],
                        max_tokens=800
                    )
                    
                    ai_response = response.choices[0].message.content
                    st.markdown(ai_response)
                    st.session_state.messages.append({"role": "assistant", "content": ai_response})
                    
                except Exception as e:
                    # Robust Error Handling
                    friendly_error = f"❌ **API Error:** Kuch masla pesh aya hai. Please check your Groq API status. Details: `{str(e)}`"
                    st.error(friendly_error)
                    st.session_state.messages.append({"role": "assistant", "content": friendly_error})

# Footer Note
st.markdown('<div class="footer">Built with ❤️ using Streamlit & Groq</div>', unsafe_allow_html=True)