# Reasoning taks ## Reasoning Tasks

The NDSA ontology supports three reasoning tasks for evaluating data sharing offers: validity, applicability, and acceptability.

The corresponding SHACL shapes, SPARQL queries, and instructions for executing these tasks are available at the following links:

- [Syntactic Offer Validity](./offer-shapes.ttl) contains SHACL shapes to validate the syntax of an offer 
- [Semantic Offer Validity](./validity-semantic.rq) Contains SPARQL query for checking the offer semantic validity
- [Offer Applicability](./acceptability.rq) contains SPARQL query to check the applicability of the offer based on the state of the world
- [Offer Acceptability](./acceptability.rq) contains SPARQL query to check the acceptability of the query based on the party preference.

To run the reasoning tasks queries we can use the script [../ComptencyQuestions/run-CQs.py](../CompetencyQuestions/run-CQs.py)

