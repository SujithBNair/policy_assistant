import streamlit as st
from services.pdf_service import extract_pages

st.set_page_config(page_title='Regulatory Intelligence Platform', layout='wide')
st.title('Regulatory Intelligence Platform - Phase 1')

uploaded_file = st.file_uploader('Upload Policy PDF', type=['pdf'])

if uploaded_file:
    pages = extract_pages(uploaded_file)
    st.success(f'Loaded {len(pages)} pages')

    for page in pages:
        with st.expander(f"Page {page['page']}"):
            st.write(page['text'])
