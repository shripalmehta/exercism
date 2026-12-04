def proteins(strand):
    
    my_dict = {
        "AUG": "Methionine",
        "UUU": "Phenylalanine",
        "UUC": "Phenylalanine",
        "UUA": "Leucine",
        "UUG": "Leucine",
        "UCU": "Serine",
        "UCC": "Serine",
        "UCA": "Serine",
        "UCG": "Serine",
        "UAU": "Tyrosine",
        "UAC": "Tyrosine",
        "UGU": "Cysteine",
        "UGC": "Cysteine",
        "UGG": "Tryptophan",
        "UAA": "STOP",
        "UAG": "STOP",
        "UGA": "STOP"
    }
    
    codons = []
    while len(strand):
        codons.append(strand[:3])
        strand = strand[3:]
    # print (codons)

    my_list = []
    for i in codons:
        my_list.append(my_dict[i])
    # print (my_list)

    if "STOP" in my_list:
        my_list = my_list[:my_list.index("STOP")]

    return my_list

