# project 02: FASTA file sequence parser
# biotech concepts: parsing NCBI FASTA format (>header and multi line DNA sequence)
# python concepts: multi-line strings, .splitlines(), .startswith(), dictionaries

print("=== FASTA sequence parser ===")

# sample multi-sequence FASTA data (standard NCBI format)
fasta_data = """
>gene_01_BRCA1_prrtical homo sapiens
ATGGATTTATCTGCTCTTCGCGTTCGCGTTGAAGAAGTACAAAATGTCATTAATGCTATGCAGAAA
ATCTTAGAGTGTCCCATCTGTCTGGAGTTGATCAAGGAACCTGTCTCCACAAAGTGTGAC
>gene_02_TP53_partical homo sapiens
ATGGAGGACCGCAGTCAGATCCTAGCGTCGAGCCCCCTCTGAGTCAGGAAACATTTTC
AGACCTATGGAAACTACTTCCTGAAAACAACGTTCTGTCCCCCTTGCCGTCCCAAGCAAT
"""

sequence = {}
current_header = ""

for line in fasta_data.strip().splitlines():
  if line.startswith(">"):
    current_header = line[1:].strip()
    sequence [current_header] = ""
  else:
    sequence[current_header] += line.strip()

# display parsed sequence and thier lengths
print("\ntotal sequence parsed:", len(sequence))
for header, seq in sequence.items():
  print("\nheader:", header)
  print("length:", len(seq), "bp")
  print("sequence preview:", seq[:30] + "...")
