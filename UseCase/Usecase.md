# Data-sharing negotiation use case

This document describes a data-sharing negotiation scenario modeled with the [NDSA ontology](../ontology/NDSA-Ontology.ttl). The scenario is based on the
[GA4GH Model Data Access Agreement](./GA4GH%20DAA%20Template%20Clauses.pdf), a template for sharing health-related research data.

The **data provider** is a medical research institute. The **data consumer** is a biomedical research team at a university. The **data product** is a dataset
concerning cancer patients. Before the data is shared, the parties negotiate the terms and requirements derived from the agreement template.

## Provisions from the agreement template

The table summarizes the provisions extracted from the template, together with their modality, activation condition, issue, and value. Clause categories follow the classification used in the paper  
| Clause ID | Clause Category | Modality | Requirement | Activation Condition | Issue | Value |
|---|---|---|---|---|---|---|
| 2 | Use | Obligation | Use data only for the agreed purpose | — | Purpose of use | Agreed purpose of use |
| 3 | Reporting and monitoring | Obligation | Submit a report on data use | Termination or completion of the research project | Reporting | Data use |
| 3 | Reporting and monitoring | Obligation | Submit a list of members having access to the data | — | Reporting | Members |
| 3 | Reporting and monitoring | Obligation | Notify the data provider | Addition or removal of research team members | Notification | Modification of members |
| 3 | Reporting and monitoring | Obligation | Each research team member must agree to and confirm compliance with the conditions | — | Member compliance | Agreed |
| 4 | Intellectual property | Permission | Duplicate the data | — | Action | Duplicate data |
| 4 | Intellectual property | Prohibition | Sell the data | — | Action | Sell data |
| 4 | Intellectual property | Prohibition | Transfer any intellectual property | — | Action | Transfer intellectual property |
| 4 | Intellectual property | Prohibition | Use data in a manner that prevents or blocks access to it | — | Use | Block access to data |
| 4 | Intellectual property | Permission | Perform further research and obtain intellectual property rights in downstream discoveries | — | Action | Further research |
| 5 | Sharing and third parties | Prohibition | Transfer data to third parties outside the research team | — | Action | Transfer data to third parties |
| 5 | Sharing and third parties | Obligation | Establish a separate data sharing agreement for the third party | — | Agreement | Third-party agreement |
| 6 | Compliance and enforcement | Obligation | Notify the data provider of contractual breaches | Awareness of a contractual breach | Notification | Contractual breach |
| 7 | Confidentiality | Obligation | Use and preserve data without violating confidentiality | — | Confidentiality | Preserve confidentiality |
| 8 | Compliance and enforcement | Prohibition | Cause harm to research participants | — | Impact | Harm to research participants |
| 9 | Intellectual property | Obligation | Include the attribution statement | Publication of new findings | Attribution | Attribution statement |
| 10 | Data destruction | Obligation | Destroy the data | Data no longer useful or agreement termination | Action | Destroy data |
| 10 | Data destruction | Prohibition | Retain copies of the data | — | Action | Retain data |
| 11 | Security | Obligation | Implement and maintain reasonable security levels | — | Security level | Necessary |
| 11 | Security | Obligation | Allow the data provider to audit security measures | Upon written request | Audit | Audit by the provider |
| 12 | Compliance and enforcement | Obligation | Stop data processing | Breach of a contractual clause | Action | Stop data processing |
| 15 | Contract life cycle | — | Renew the agreement under the same conditions | After one year | Agreement renewal | Renew under the same conditions |

## Negotiable and non-negotiable issues

| Issue | Negotiability |
|---|---|
| Access duration | Negotiable |
| Purpose of use | Non-negotiable |
| Data sale | Non-negotiable |
| Storage location | Negotiable |
| Confidentiality measurement | Non-negotiable |
| Price | Negotiable |
| Reporting | Negotiable |

# Interdepencies 
Here we extract the different relationships between the provision in the clause:
|Relationship |id clause|provisions 1| provision 2|
|------|-------|---|---|
|`specifies` |11|Security measurements must include: physical, organisational and technological safeguards|Must implement the security measurements| 
|`restricts`| 2| Prohibition to use data for unapproved reasons |Prohibition to use data for unapproved reasons |
|`complements`|3| Obligation members to comply with the requirements | Obligation members to comply with the requirements|
|`isException`|4| Permission to share data who obtain approval with external separate agreement | prohibition to share data to third party |
|`dependsOn`|15|Retain access| Renew the contract with the same requirements|
|`hasRemedy`|12| Prohibition of unauthorised disclosure | Notify the data provider of the breach |
|`precedes`|10| Permission to retain data, such as its anonymisation, its archiving |Obtain explicit approval from the data provider |

# Negotiation Profiles 
In this case we consider only the ordinal preferences as an expressive way to represent the preferences toward values of the issue 
## Accptable values
|Issue | Data provider| Data consumer |
|----|-----|--------|
|Access Duration | {12, 18} | {18, 24, 36}|
|Price | {500, 700} | {350, 400, 500}|
|Storage location | {Provider, university} | {University}|
|Reporting| {1, 3} |{3, 6}|

### Ordinal preferences

| Issue | Data provider | Data consumer |
|---|---|---|
| Access duration (months) | 12 > 18 | 36 > 24 > 18 |
| Price | 700 > 500 | 350 > 400 > 500 |
| Storage location | Provider > University | University > Provider |
| Reporting interval (months) | 1 > 3 | 6 > 3 |

### Issue weights

| Issue | Data provider | Data consumer |
|---|---|---|
| Access duration | 0.30 | 0.40 |
| Price | 0.25 | 0.25 |
| Storage location | 0.30 | 0.20 |
| Reporting | 0.15 | 0.15 |

The weights for each party sum to 1.

## State of the world

The following facts describe the state of the World.

| Fact | State |
|---|---|
| Consumer compliance | Confirmed |
| Research team members | Identified and approved by the provider |
| Security and confidentiality measures | Implemented |
| University secure-storage infrastructure | Available |
| Storage location | Approved by the provider |


## Governance framework

| Rule type | Rule |
|---|---|
| Business rule | The provider must approve members who can access the data product. |
| Technical rule | The provider must approve the storage infrastructure. |
| Legal rule | Data access is suspended if ethical approval is revoked. |


## Negotiation rounds


| Issue | Round 1: Provider offer | Round 2: Consumer counteroffer | Round 3: Provider compromise |
|---|---|---|---|
| Access duration | 12 months | 36 months | 18 months |
| Price | 700 | 400 | 500 |
| Storage location | Provider | University | University |
| Reporting frequency | Monthly | Every six months | Every three months |

The third round offer leads to the final agreement.


# Instatiation 
[extracted-provisions.ttl](./extracted-provisions.ttl) represents an RDF file that represent the clauses represented in GA4GH template 
[negotiation-instanciation.ttl](./negotiation-instanciation.ttl) represents an RDF file for the negotiation use case 
