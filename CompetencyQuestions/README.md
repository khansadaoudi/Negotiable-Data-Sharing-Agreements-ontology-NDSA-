# Competency Questions

This directory contains the SPARQL competency questions for the NDSA ontology and the script used to execute them.



| ID | Source | Competency Questions |
|---|---|---|
| 1 | Contractual | **CQ1:** What are the clauses that constitute the data sharing agreement? |
| 2 | Contractual and Negotiation | **CQ2:** What are the parties participating in the agreements and what are their roles ? |
| 3 | Contractual | **CQ3:** What are the different provisions contained in each clause  ? |
| 4 | Contractual | **CQ4:** What are the permissions, the obligations and the prohibitions presented in the agreements? |
| 5 | Contractual relationships | **CQ5:** What are the dependencies between the provisions? |
| 6 | Contractual | **CQ6:** What are the conditions that activate a provision in the agreement? |
| 7 | Negotiation | **CQ7:** What are the negotiable and non negotiable elements in the agreement? |
| 8 | Contractual | **CQ8:** What are the provisions that are triggered by legal rule? |
| 9 | Negotiation | **CQ9:** What are the acceptable values that a party selects concerning a specific issue ? |
| 10 | Negotiation | **CQ10:** What are the different offers exchanged during the negotiation process? |


## Running a competency question

The `run-CQs.py` script loads the NDSA ontology together with an RDF instantiation and executes one SPARQL query file.

From this directory, run:

```bash
python run-CQs.py --query query.rq --rdf instanciation.ttl

``

- `--query` specifies the SPARQL query file.
- `--rdf` specifies the Turtle file used as the RDF instantiation.


Use the `../UseCase/extracted-provisions.ttl` file that contains extracted provisions for competency questions related to contractual content:

```bash
python run-CQs.py --query CQ3.rq --rdf ../UseCase/extracted-provisions.ttl
```

Use the `../UseCase/negotiation-instanciation.ttl` file for competency questions related to negotiation:

```bash
python run-CQs.py --query CQ7.rq --rdf ../UseCase/negotiation-instanciation.ttl
```