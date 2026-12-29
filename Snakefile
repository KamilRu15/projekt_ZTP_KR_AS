IDS, = glob_wildcards("species_tree_{id}.txt")

rule all:
    input:
        expand("sym_{id}/mala", id=IDS),
        expand("sym_{id}/duza", id=IDS)
        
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
