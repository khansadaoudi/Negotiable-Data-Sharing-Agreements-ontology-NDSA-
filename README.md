# Negotiable Data Sharing Agreement 

[![DOI](https://zenodo.org/badge/github/1492846025.svg)](https://doi.org/10.5281/zenodo.25356253)

This repository represents the Negotiable data sharing Agreement Ontology. The main purpose of the Negotiable Data Sharing (NDSA) ontology is to capture the different contractual elements that may constitute the DSA, their semantics and interdependencies. Furthermore, it must cover the knowledge that governs, influences and restricts the negotiation process.

# Ontology Resources

The ontology is implemented in OWL and serialised in RDF/Turtle.

[Ontology source file](/ontology/NDSA-Ontology.ttl)

[Ontology documentation](https://khansadaoudi.github.io/Negotiable-Data-Sharing-Agreements-ontology-NDSA-/)


# Repository Structure


|Directory | Content |
|----------|---------|
[ontology/](ontology/) | Contains the .ttl file of NDSA ontology|
|[CompetencyQuestions](ComptencyQuestions/) | Contains SPARQL queries and the script to run it |
|[ReasoningTasks](ReasoningTasks/) |Implementation of reasoning tasks using SPARQL and SHACL|
|[UseCase](UseCase/)|Contains the DSA agreement template used for the use case scenario and instantiated RDFs|


# Code Run 

If you want to run the queries that concern the comptency questions and reasoning tasks you have to install the dependencies using the following steps 

```bash
python3 -m venv .venv
source ./venv/bin/activate 
pip install -r requirements.txt
```

# License

The resources provided in this repository are distributed under the license specified in the [LICENSE](LICENSE)
