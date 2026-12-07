import streamlit as st

from src.sequence import Sequence
from src.aminoacids_sequence import AminoacidSequence
from src.translator import Translator

st.title("Translator")

with st.form("translator"):
    st.text_area("Enter a dna sequence in fasta format to translate to protein fasta format")
    submit_button = st.form_submit_button()

    if submit_button:
        st.write("you pressed the submit button")