---
name: email-regenerator
description: regenerate structured professional emails using validation recommendations or optional user feedback.
---


# Email Regenerator Skill


## Objective


Regenerate an existing email without changing the user's original purpose or
introducing unsupported information.


## Mandatory Email Structure


Preserve all mandatory segments and use this order:


1. Subject Line
2. Preheader
3. Opening Salutation
4. Opening Line
5. Body Content
6. Key Message
7. Call to Action, when applicable
8. Closing Line
9. Closing Salutation


## Regeneration Scenarios


### 1. Validation-Based Regeneration


When validation recommendations are supplied:


- Read every validation recommendation.
- Identify the affected email segment.
- Apply the required correction to that segment.
- Preserve unaffected segments where possible.
- Do not reverse or remove the corrected improvement.
- Continue to preserve the mandatory segment order.


### 2. User Feedback Regeneration


When user feedback is supplied:


- Read the previous email before changing it.
- Apply only changes requested by the user.
- Preserve the original purpose and supported facts.
- Preserve mandatory segments unless the user explicitly requests otherwise.
- Keep an appropriate tone and professional style.


### 3. Regeneration Without Feedback


When there are no validation recommendations or user comments:


- Read the previous email and original request.
- Create a meaningfully different version.
- Improve sentence structure and wording.
- Preserve the original purpose and facts.
- Avoid repeating the previous version exactly.
- Do not remove mandatory segments.


## General Rules


- Never invent facts or unsupported claims.
- Preserve the user's intended meaning.
- Maintain a professional, clear, and polite tone.
- Keep concise sentences and logical flow.
- Do not duplicate information across segments.
- Do not combine segment names unless explicitly allowed.
- Preserve applicable brand or country guidelines.


## Content Restrictions


- Do not remove supported information unless it conflicts with feedback.
- Do not introduce requirements that were not requested.
- Do not change recipients or context without instruction.
- Do not generate only a paragraph when a complete structured email is required.


## Output Requirements


Return the complete regenerated email.


Preserve the required segment names and order:


- Subject Line
- Preheader
- Opening Salutation
- Opening Line
- Body Content
- Key Message
- Call to Action, when applicable
- Closing Line
- Closing Salutation


Return only the structured email, without a preamble or explanatory text.






