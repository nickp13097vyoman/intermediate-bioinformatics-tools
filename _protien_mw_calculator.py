# project 04: protein molecular weight calculator
# biotech concept: calculating polypeptide mass in daltons (Da)  and kilodaltons (kDa)
# python concepts: dictionaries {}, for loop, round()

print("=== protein molecular weight calculator ===")

# average molecular weight of each amino acid in daltons (Da)
aa_wieghts = {
  "A": 89.09, "R": 174.20, "N": 132.12, "D": 133.10,
  "C": 121.16, "E": 147.13, "Q": 146.15, "G": 75.07,
  "H": 155.16, "I": 131.18, "L": 131.18, "K": 146.19,
  "M": 149.21, "F": 165.19, "P": 115.13, "S": 105.09,
  "T": 119.12, "W": 204.23, "Y": 181.19, "V": 117.15
}

protein_seq = input("enter protein sequence (1-letter codes, e.g., MVLSPADKTNVK): ").upper().strip()

total_wieght = 0.0

for aa in protein_seq:
  total_wieght += aa_wieghts.get(aa, 0)

# subtract water molecules (18.015 Da) lost during peptide bond formation
if len(protein_seq) > 1:
  total_wieght -= (len(protein_seq) - 1) * 18.015

print("\n--- protien mass result  ---")
print("protein length: ", len(protien_seq), "amino acids")
print("molecular weight: ", round(total_wieght, 2), "Da")
print("molecular wieght: ", round(total_wieght / 1000, 2), "kDa")
