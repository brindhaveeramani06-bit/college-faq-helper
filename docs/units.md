# Units of work and bolts

| Unit | What it builds | Requirements | Day | Done when |
|------|----------------|--------------|-----|-----------|
| U1 | Web page, user input validation, and health page | R1, R6 | 17 | Pass tests for R1 and R6. The web page loads correctly, invalid input is handled, and the health page confirms the application is running. |
| U2 | FAQ search and retrieval | R2 | 18 | Search returns the correct FAQ section for valid questions. Search tests pass successfully. |
| U3 | AI-generated answers using retrieved FAQ only | R2, R5 | 19 | AI answers are generated only from the retrieved FAQ section and include the source reference. Pass tests for R2 and R5. |
| U4 | Unknown question handling, AI failure handling, and safety limits | R3, R4 | 20 | Unknown questions display the proper fallback message, AI failures are handled safely, and all pass tests for R3 and R4 succeed. |

## Bolt

A bolt is one short work cycle:

1. Plan
2. Build
3. Test
4. Review
5. Save

Always complete units in this order:

**U1 → U2 → U3 → U4**

Do **not** start the next unit until the current unit passes all of its tests.

Approved by: ______________________

Date: ______________________