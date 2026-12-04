def to_rna(dna_strand):
    return dna_strand.replace("G","X").replace("C","G").replace("A","U").replace("T","A").replace("X","C")
