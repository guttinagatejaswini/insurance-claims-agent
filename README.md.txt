Autonomous Insurance Claims Processing Agent

This project processes First Notice of Loss (FNOL) insurance documents.
It extracts important claim details, checks for missing information,
and routes claims based on predefined business rules.

Approach:
1. FNOL documents are read as text files.
2. Required fields are extracted using keyword matching.
3. Mandatory fields are validated.
4. Claims are routed to the correct workflow based on rules.

Routing Rules:
- Missing mandatory fields -> Manual Review
- Suspicious keywords (fraud, staged, inconsistent) -> Investigation Flag
- Injury claims -> Specialist Queue
- Estimated damage less than 25000 -> Fast-track

Technology Used:
- Python 3
- Standard Python libraries

How to Run:
1. Open Command Prompt
2. Go to the src folder
3. Run the command: python claims_agent.py

Output:
The program prints a JSON output containing extracted fields,
missing fields, routing decision, and reasoning.

