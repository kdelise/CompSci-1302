"""
Program Description: This program takes a given DNA sequence translates it to a protein sequence.

Author:
"""

import helper

def transcription(dna_sequence):
    complement = ''

    # Create the Base Pair Complement
    for nucleotide in dna_sequence:
        if nucleotide == 'A':
            complement += 'T'
        elif nucleotide == 'T':
            complement += 'A'
        elif nucleotide == 'C':
            complement += 'G'
        elif nucleotide == 'G':
            complement += 'C'

    # Replace Thymine with Uracil
    mrna = complement.replace('T', 'U')

    return mrna

def translate(mrna):
    protein = ''

    # Split mrna into nucleotide triplets
    triplets = helper.chunk(mrna, 3)

    # Replace Triplets with Amino Acids
    for triplet in triplets:
        protein += helper.amino_acids[triplet] + " "

    return protein


dna = 'TACGCAGAAAAAAATCAGCGGGGTTGTTGGTCATTAGTCTGAATT'

print('DNA Sequence')
print(dna)
print()

mrna = transcription(dna)

print('mRNA Sequence')
print(mrna)
print()

protein = translate(mrna)

print('Protein Sequence')
print(protein)
