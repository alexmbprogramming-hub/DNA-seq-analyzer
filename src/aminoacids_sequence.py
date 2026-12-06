import re

class AminoacidSequence():

    #We define the variables:
    name = ""
    sequence = ""

    def __init__(name, sequence):
        aminoacids = ['A', 'R', 'N', 'D', 'B', 'C', 'E', 'Q',
                      'Z', 'G', 'H', 'I', 'L', 'K', 'M', 'F',
                      'P','S', 'T', 'W', 'Y', 'V', '*']
        aminoacids_pattern = "^["
        for aminoacid in aminoacids:
            aminoacids_pattern += aminoacid
        aminoacids_pattern += "]+$"
        if not re.fullmatch("^[\w]+", name):
            raise Exception("The name of a sequence has to be just alphanumeric numbers or underscore")
        else:
            if not re.fullmatch():
                raise Exception("The sequence can have just the aminoacid notation")
            else:
                self.name = name
                self.sequence = sequence
            