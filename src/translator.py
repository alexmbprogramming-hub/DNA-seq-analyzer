import re as re
import numpy as np
from .sequence import Sequence
from .aminoacids_sequence import AminoacidSequence

# In here we will make a translator from dna to protein, and from a file kind to another.

class Translator:

    codon_protein = np.array([['UU[UC]', 'UU[AG]', 'UC.', 'UA[UC]', 'UA[AG]', 'UG[UC]', 'UGA', 'UGG',
                               'CU.', 'CC.', 'CA[UC]', 'CA[GA]', 'CG.', 'AU[ACU]',
                               'AUG', 'AC.', 'AA[CU]', 'AA[GA]', 'AG[CU]', 'AG[AG]', 'GU.', 'GC.',
                               'GA[CU]', 'GA[AG]', 'GG.'],
                              ['F', 'L', 'S', 'Y', '*', 'C', '*', 'W', 'L', 'P', 'H', 'Q', 'R',
                               'I', 'M', 'T', 'N', 'K', 'S', 'R', 'V', 'A', 'D', 'E', 'G']])


    def __init__(self):
        pass
# The sequence variable has to be a sequence type object to work
    def translate_rna_to_aminoacids(self, sequence):
        sequence.sequence = sequence.sequence.upper()
        sequence.sequence = re.sub("T", "U", sequence.sequence)
        aminoacids_sequence = ""
        i = 1
        codon = ""
        for nucleotide in sequence.sequence.upper():
            if i == 1:
                codon = nucleotide
            else:
                codon += nucleotide
            if i < 3:
                i += 1
            else:
                j = 0
                for codon_pattern in self.codon_protein[0]:
                    if(re.fullmatch(codon_pattern, codon)):
                        aminoacids_sequence += self.codon_protein[1, j]
                    j += 1
                i = 1
        return aminoacids_sequence