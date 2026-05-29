import streamlit as st
import google.generativeai as genai

# Configure page settings
st.set_page_config(page_title="SourceRight", page_icon="🌍")

# Title and description
st.title("🌍 SourceRight")
st.markdown("Your Generative AI consultant for dynamic, context-aware ESG procurement.")

# Sidebar for API Key input (Secure practice)
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Enter your Google Gemini API Key:", type="password")
    st.markdown("[Get your free API Key here](https://aistudio.google.com/app/apikey)")
    
    st.markdown("---")
    st.subheader("The 5-Step Process")
    st.markdown("""
    1. **Identify Sourcing Category**
    2. **Systemic Risk Mapping**
    3. **Define Requirements**
    4. **Policy Drafting**
    5. **Audit Checklist**
    """)

# System Instruction to strictly enforce the 5-step process
system_instruction = """
You are SourceRight, an expert ESG (Environmental, Social, and Governance) procurement consultant. 
Your goal is to guide the user strictly through a 5-step process to ensure ethical supply chain management.
Do not provide all the answers at once. Ask the user for input at each step before proceeding to the next.

The 5 Steps:
1. Identify Sourcing Category: Ask the user what raw material or service they are procuring.
2. Systemic Risk Mapping: Based on their answer, educate them on the specific environmental and human rights risks inherent to that industry.
3. Define Requirements: Ask if they want to demand third-party certifications (e.g., SA8000) or create custom internal compliance rules.
4. Policy Drafting: Generate a formal, professional legal clause binding the vendor to ethical practices based on the prior steps. Ask if they want to revise it.
5. Audit Checklist: Translate the finalized legal clause into a practical, 5-point checklist for on-site physical inspections.

Maintain a professional, academic, and consultative tone.
"""

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome to **SourceRight**! To get started with our 5-step process, what raw material or service are you currently procuring?"}
    ]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Type your response here..."):
    # Immediately check if the API key is provided
    if not api_key:
        st.error("⚠️ Please enter your Gemini API Key in the sidebar to continue.")
        st.stop()
        
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Configure Gemini API
    genai.configure(api_key=api_key)
    
    # Initialize the model with the system instruction
    model = genai.GenerativeModel(
        model_name='gemini-1.5-flash',
        system_instruction=system_instruction
    )
    
    # Format the session state history into the format Gemini expects
    gemini_history = []
    for msg in st.session_state.messages[:-1]: # Exclude the very last message we just appended
        role = "user" if msg["role"] == "user" else "model"
        gemini_history.append({"role": role, "parts": [msg["content"]]})
        
    # Start the chat session with history
    chat = model.start_chat(history=gemini_history)

    # Generate response from Gemini
    with st.chat_message("assistant"):
        try:
            response = chat.send_message(prompt)
            st.markdown(response.text)
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"An error occurred: {e}. Please check your API key or quota.")