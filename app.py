import streamlit as st
from dialog_manager import DialogManager

st.set_page_config(page_title="Neuro-Symbolic Restaurant Agent", page_icon="🍽️", layout="centered")

st.title("🍽️ Neuro-Symbolic Restaurant Agent")
st.markdown("A Goal-Driven Conversational Agent using **LLM**, **RAG**, and **ASP (clingo)**.")

# Initialize DialogManager in session state so it's not recreated on every run
if "dm" not in st.session_state:
    st.session_state.dm = DialogManager()
    st.session_state.chat_history = []

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("E.g., Find a vegan meal under $15")

if user_input:
    # 1. Display user message
    st.chat_message("user").markdown(user_input)
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    
    # 2. Process with DialogManager
    with st.spinner("Processing neuro-symbolic pipeline..."):
        # We capture the processing steps for visual feedback
        # Since DialogManager prints to stdout, we can modify it or just show the final result.
        # For simplicity, we just use process_input to get the final string.
        # But to show the architecture nicely, we'll extract intents manually for the UI.
        
        dm = st.session_state.dm
        
        # Step 1: LLM
        llm_resp = dm.llm.extract_intent_and_entities(user_input)
        entities = llm_resp['entities']
        
        # Step 2: RAG
        retrieved = dm.rag.retrieve_menu_items(entities)
        
        # Step 3: ASP
        try:
            valid_items = dm.asp.solve(retrieved, entities)
        except Exception as e:
            valid_items = []
            st.error(f"ASP Error: {e}")
            
        # Formulate response
        if not valid_items:
            response = "no available"
        else:
            response = "Here are the recommended meals that have been verified against your constraints:\n"
            for item in valid_items:
                response += f"- **{item['name']}** (${item['price']:.2f})\n"
                
    # 3. Display the breakdown in an expander
    with st.expander("🔍 View Explanation Trace (Neuro-Symbolic Pipeline)", expanded=True):
        st.markdown("### 🧠 1. Large Language Model (LLM)")
        st.json(llm_resp)
        
        st.markdown(f"### 📚 2. Retrieval-Augmented Generation (RAG)")
        st.write(f"Retrieved {len(retrieved)} items from the Menu Database.")
        
        st.markdown("### ⚙️ 3. Answer Set Programming (ASP)")
        st.write(f"Logical constraints applied using `clingo`.")
        st.write(f"Found {len(valid_items)} valid item(s) satisfying rules.")
        
    # 4. Display agent message
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.chat_history.append({"role": "assistant", "content": response})
