---
name: email-validator
description: validate structured professional emails and provide specific improvements.
---


# Email Validator Skill


## Objective


Validate the generated email against the original request and the required
email structure.


## Validation Checklist


1. Grammar
2. Professional tone
3. Clarity
4. Required subject line
5. Completeness
6. Alignment with the user's instructions
7. Mandatory segment presence
8. Required segment order
9. Unsupported or fabricated information
10. Avoidance of duplicated or unnecessary content


## Mandatory Email Segments


Verify that the email contains these segments in the required order:


1. Subject Line
2. Preheader
3. Opening Salutation
4. Opening Line
5. Body Content
6. Key Message
7. Call to Action, when applicable
8. Closing Line
9. Closing Salutation


## PASS Requirements


Return PASS only when:


- The email follows the original request.
- The tone remains professional and polite.
- The language is clear and concise.
- Every applicable segment is present.
- The segment order is correct.
- No unsupported facts or claims are introduced.
- The email is complete and logically structured.


## FAIL Requirements


Return FAIL when one or more requirements are not satisfied.


## Recommended Actions


When returning FAIL:


- Provide specific, actionable recommendations.
- Identify the affected email segment when possible.
- Explain what should be corrected or added.
- Do not invent requirements that were not requested.
- Do not introduce unsupported facts or claims.
- Keep recommendations concise and practical.
- Assign no recommendations when the status is PASS.


## Output Requirements


Return a structured validation result containing:


- status: PASS or FAIL
- recommended_actions: an array of specific improvement actions




