IDS, = glob_wildcards("species_tree_{id}.txt")
WARIANTY = ["mala", "duza"]

rule all:
    input:
        expand("wyniki_{id}/{wariant}/ukorzenione.txt", id=IDS, wariant = WARIANTY)
        
rule symulacja_drzew_genow:
    input:
        species_tree = "species_tree_{id}.txt"
    output:
        mala = directory("sym_{id}/mala"),
        duza = directory("sym_{id}/duza")
    shell:
        """
        simphy -S "$(cat {input.species_tree})" -RL f:10 -SP f:1000 -SU f:1e-8 -LB f:1e-6 -CS 123 -O {output.mala}
        simphy -S "$(cat {input.species_tree})" -RL f:10 -SP f:1000 -SU f:1e-6 -LB f:1e-5 -CS 123 -O {output.duza}
        """
        
rule ukorzenianie_drzew_genow:
    input:
        species_tree = "species_tree_{id}.txt",
        sym_dir = lambda wc: f"sym_{wc.id}/{wc.wariant}"
    output:
        nieukorzenione = "wyniki_{id}/{wariant}/nieukorzenione.txt",
        ukorzenione = "wyniki_{id}/{wariant}/ukorzenione.txt"
    shell:
        """
        mkdir -p "$(dirname {output.ukorzenione})"
        cat {input.sym_dir}/1/g_trees*.trees | urec -p -G - > {output.nieukorzenione}
        urec -m b_ -D 1 -L 0 -S {input.species_tree} -G {output.nieukorzenione} -roes | sed 's/$/;/' > {output.ukorzenione}
        """
