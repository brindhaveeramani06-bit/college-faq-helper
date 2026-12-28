# Requirements

| ID | Requirement | Pass Test |
|----|-------------|-----------|
| R1 | A student can type a question on a web page. | Empty input shows **"Please enter a question."** Questions longer than 300 characters are refused. |
| R2 | The application answers covered questions using only the approved college FAQ and displays the relevant FAQ heading. | Ask **"When does the library open?"** The correct answer and the heading **"Library Timings"** are displayed. |
| R3 | If a question is not covered by the approved college FAQ, the application displays **"I do not know. Please contact the office."** | Ask **"Who won yesterday's cricket match?"** The application displays **"I do not know. Please contact the office."** |
| R4 | If the AI service cannot be used, the application displays the matching FAQ text directly. | Remove the API key and ask a question from the FAQ. The matching FAQ text is still displayed. |
| R5 | The API key is never stored in the source code or uploaded to GitHub. | Search the repository. No API key is found in the source code or GitHub repository. |
| R6 | The application provides a health check endpoint to confirm that it is running. | Visit **/health**. The application returns **{"status":"ok"}**. |

## User Stories

- As a student, I want quick answers to college questions so that I do not need to visit the office.
- As office staff, I want answers to come only from the approved college FAQ so that incorrect information is never shown.
- As a student, I want to see the FAQ section used for the answer so that I can trust the information.

## Assumptions

- An approved college FAQ document is available.
- Students will access the application through a web browser.
- The FAQ content is maintained by the college.

Approved by: ____________________

Date: ____________________