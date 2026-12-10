import streamlit as st
import re
from src.sequence import Sequence
st.title("DNA sequence analyzer")

#This is the form that will ask for the fasta DNA sequence
with st.form(key="my_form"):
    st.write("Here you can input a sequence in FASTA and the programm will check all the information about this file")
    input_string = st.text_area("Input the sequence you want to analyze in fasta format", )
    submit_btn = st.form_submit_button("Submit")

    fasta_pattern = "^>[a-zA-Z0-9_.-]+\n[ATCGatcgUu]+$"

    sequence_name = ""
    sequence_string = ""

    if submit_btn:
        if not input_string:
            st.warning("Please fill the above rectangle")
        elif not re.search(fasta_pattern, input_string):
            st.warning("The entered data is not in fasta")
        else:
            sequence_split = input_string.split("\n", 1)
            sequence_name = re.sub('>', '', sequence_split[0])
            sequence_string = sequence_split[1]
            dna_sequence = Sequence(sequence_name, sequence_string)
            data = dna_sequence.nucleotides_table()

            st.header("Nucleotide's information")
            st.dataframe(data)
            st.subheader("Size of the sequence")
            st.write(str(len(dna_sequence.sequence)))
            st.subheader("Reverse sequence:")
            st.markdown(f"5' **" + str(dna_sequence.complementary_string()) + "** 3'")
            st.write("notice that the reverse sequence goes in the opposite direction of the forward sequence since both of them are shown from 5' to 3'")
