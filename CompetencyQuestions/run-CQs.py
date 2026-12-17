from rdflib import Graph
import argparse


def run_query(query_file, data_file):

    g = Graph()

    g.parse("../ontology/NDSA-Ontology.ttl", format="ttl")
    g.parse(data_file, format="ttl")

    with open(query_file, "r") as f:
        query = f.read()

    results = g.query(query)

    for row in results:
        print(row)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Execute Competency Questions on the NDSA ontology."
    )

    parser.add_argument("--query", required=True,
                        help="Path to the competency question SPARQL query file")

    parser.add_argument("--rdf", required=True,
                        help="Path to the RDF instantiation file concerned by the competency question")

    args = parser.parse_args()

    run_query(args.query, args.rdf)