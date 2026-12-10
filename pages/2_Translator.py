import streamlit as st
import re
from src.sequence import Sequence
from src.aminoacids_sequence import AminoacidSequence
from src.translator import Translator

st.title("Translator")

with st.form("translator"):
    dna_sequence_input = st.text_area("Enter a dna sequence in fasta format to translate to protein fasta format")
    submit_button = st.form_submit_button()

    if submit_button:
        dna_sequence_input_array = dna_sequence_input.split("\n")
        dna_sequence_input_array[0] = re.sub(">", "", dna_sequence_input_array[0])
        dna_sequence = Sequence(dna_sequence_input_array[0], dna_sequence_input_array[1])
        translator = Translator()
        protein_sequence = translator.translate_rna_to_aminoacids(dna_sequence)
        st.write("\>" + dna_sequence_input_array[0] + "\n\n" + protein_sequence)