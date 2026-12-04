def to_rna(dna_strand):
    nucleotide_list = list(dna_strand)
    dna_to_rna = {
        'G': 'C',
        'C': 'G',
        'T': 'A',
        'A': 'U'
    }
    rna_strand = "".join(dna_to_rna[i] for i in nucleotide_list)
    return rna_strand

