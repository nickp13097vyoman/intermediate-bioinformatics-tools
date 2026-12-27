# project 03: open reading frame (ORF) finder
# biotech concept: gene prediction by scanning from start codon (ATG) to stop codons (TAA, TAG, TGA)
# python concepts: .find(), range(start, stop, step), string slicing, lists

print("=== open reading frame (ORF) finder ===")

dna_seq = input("enter a DNA sequence (e.g., CCCATGGCTAGCTAAAGG): ").upper().strip()
stop_codons = ["TAA", "TAG", "TGA"]

# find the first start codon (ATG)
start_index = dna_seq.find("ATG")

if start_index == -1:
  print("no start codon (ATG) found in this DNA sequence.")   
else:
  orf_seq = ""
  # scan 3 bases (1 codon)  at a time starting from ATG
  for i in range(start_index, len(dna_seq), 3):
    codon = dna_seq[i:i+3]
    if len(codon) == 3:
      orf_seq += codon
      if codon in stop_codons:
        print("\n--- valid ORF found ---")
        print("start position:", start_index + 1)
        print("end position:  ", i + 3)
        print("ORF length:    ", len(orf_seq), "bp")
        print("ORF sequence:  ", orf_seq)
        break
      else:
        print("start with codon (ATG) but no in-frame stop codon detected.")
            
