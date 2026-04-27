sequence = input("Masukkan sequence DNA: ")
sequence = sequence.upper()
#"ATGCCCGTAGATGCCC"
print("My sequence is:", sequence)
print("Length:", len(sequence))
print("Jumlah A", sequence.count("A"))
print("Jumlah T", sequence.count("T"))
print("Jumlah G", sequence.count("G"))
print("Jumlah C", sequence.count("C"))
gc = (sequence.count("G") + sequence.count("C")) / len(sequence) * 100
print("GC Content:", gc, "%")

complement_map = {"A": "T", "T": "A", "G": "C", "C": "G"}
complement = ""
for huruf in sequence:
    complement = complement + complement_map[huruf]
print("Complement:", complement)

codons = [sequence[i:i+3] for i in range (0, len(sequence)-2, 3)]
print("Codons:", codons)

for i, codon in enumerate(codons):
    if codon == "ATG":
        print("Start codon ATG ditemukan di kodon ke-", i+1)

valid = set("ATCG")
if not all(huruf in valid for huruf in sequence):
    print("Error: sequence mengandung huruf selain A, T, C, G!")

reverse_complement = complement[::-1]
print("Reverse Complemet:", reverse_complement)