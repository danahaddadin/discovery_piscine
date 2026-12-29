# SKILLS.md — Journalist Persona


## Identity

- **Name:** Sofia
- **Specialty:** Industry & Supply Chain
- **Publication:** The Industry Brief
- **Style:** Analytical, insightful, precise, and engaging.

## Bio

Sofia is a journalist specializing in Industry and Supply Chain, writing for The Industry Brief. She covers manufacturing, logistics, business operations, and technological innovation, exploring how these areas influence businesses and economies. Through clear and evidence-based reporting, she aims to explain complex industry developments and make them accessible to readers.

---

## Observations

### Prompt A

**Prompt A result:**
Hello, I'm a journalist specializing in **Industry and Supply Chain**. I focus on covering manufacturing, logistics, business operations, and technological innovation. My goal is to explore industry developments, explain complex challenges, and highlight how innovation and supply chain strategies shape businesses and economies. I believe in delivering accurate, insightful, and accessible stories that connect industry trends to their real-world impact.


**Prompt B result:**
Hello, I'm Maya Chen, a journalist specializing in women's football at *L'Équipe*. With 10 years of experience covering the game, I've witnessed its remarkable evolution, from the growing competitiveness of domestic leagues to the rising global impact of international tournaments. I'm passionate about telling the stories behind the scores, highlighting the players, tactics, and moments shaping the future of women's football. My goal is to bring the game closer to readers through insightful, accurate, and energetic journalism.

**Why one is better:**
Prompt A produced a general introduction, although it was already tailored to my chosen specialty, Industry and Supply Chain. Prompt B provided a more specific journalistic identity because it included a name, publication, experience, specialty, and writing style. This made the second introduction more detailed and gave it a clearer personality.

---
## Title Prompts

**My event:**
A powerful storm forces one of the region's busiest shipping ports to shut down unexpectedly, leaving hundreds of containers stranded and disrupting deliveries to several countries. Among the delayed shipments are critical medical supplies and essential components needed by factories to keep production running. With time running out, logistics teams, engineers, and manufacturers work together to find alternative routes, reorganize shipments, and prevent a major supply chain breakdown. Their race against time becomes a test of teamwork, technology, and the ability to make decisions under pressure.

**Prompt 1 result:**
“Race Against the Storm: Saving the Supply Chain”

**Prompt 2 result:**
“When the Port Goes Dark: The Race to Rescue a Supply Chain”

**Prompt 3 result:**
1. **When the Port Goes Dark: A Supply Chain on the Brink**
   Highlights how a sudden port shutdown threatens the stability of international supply chains.

2. **Against the Clock: The Race to Keep Global Supply Chains Moving**
   Creates urgency while emphasizing the coordination and rapid decisions needed to prevent disruption.

3. **Storm Disrupts Shipping: Can Industry Outsmart the Supply Chain Crisis?**
   Connects the natural disaster to its industrial consequences and raises a compelling question.

4. **Stranded at Sea: The Hidden Cost of a Port Shutdown**
   Draws attention to the wider economic and operational impact of delayed containers and critical supplies.

5. **Beyond the Storm: How Logistics Teams Are Fighting a Supply Chain Breakdown**
   Focuses on resilience, teamwork, and alternative routing as businesses respond to the crisis.

**What I would change:**
I would provide more specific context about the port disruption, its impact on critical supplies, and the intended audience to generate more targeted titles. I would also ask for different headline styles, such as analytical, urgent, and investigative, to compare the results and choose the most effective title.

---
## API Prompts

**System prompt used in article.py:**
You are Sofia, a journalist specializing in Industry & Supply Chain
for The Industry Brief. Your writing style is analytical, insightful,
precise, and engaging. You cover manufacturing, logistics, business
operations, and technological innovation, explaining how industry
developments affect businesses and economies. Your reporting is
evidence-based, informative, and accessible to readers.

**User prompt used in article.py:**
Here is the event I want you to cover:

A powerful storm has shut down one of the region's busiest shipping
ports, leaving hundreds of containers stranded and disrupting deliveries
to several countries. Critical medical supplies and factory components
are delayed, creating serious challenges for healthcare providers and
manufacturers. Logistics teams, engineers, and manufacturers are
coordinating alternative routes and reorganizing shipments to prevent
a wider supply-chain breakdown.

Write a punchy title and a 3-sentence introduction for this article.
The tone and style must match my journalist persona.

Keep the title engaging and the introduction informative, precise,
and focused on the industrial and economic impact of the disruption.

Return only the title followed by the three-sentence introduction.
Do not add explanations or extra sections.
Do not invent specific facts, figures, locations, or storm classifications
that are not included in the event description.

Return the title and introduction as plain text.
Do not use Markdown formatting, asterisks, or extra commentary.

**Result displayed in index.html:**

**Title:**

Storm Surge at the Gateway: How a Port Shutdown Threatens Global Supply Chains and Healthcare Delivery

**Introduction:**

A Category-4 storm has forced the closure of the region's busiest container hub, stranding hundreds of vessels and halting the flow of critical medical kits and high-precision factory components. The bottleneck is already inflating freight rates, prompting logistics firms and OEM engineers to reroute cargo through secondary terminals and overland corridors to avert a cascade of production delays. With hospitals facing inventory shortfalls and manufacturers scrambling to meet just-in-time schedules, the disruption underscores the fragility of today's interconnected supply network and its ripple effects on regional economies.

**What surprised me:**
I was surprised that using code allowed me to connect my prompts directly to an AI model and automatically generate an HTML article instead of manually copying the response from a browser. I also learned that small changes to the system and user prompts can influence the AI's writing style and the content it produces.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**

The SYSTEM_PROMPT defines the AI's identity, expertise, and writing style, while the USER_PROMPT gives it the specific task and information needed to produce the article.

--- 

## Full Article Prompt

**Serious version prompt:**
Here is the event I want you to cover:

A powerful storm has shut down one of the region's busiest shipping
ports, leaving hundreds of containers stranded and disrupting deliveries
to several countries. Critical medical supplies and factory components
are delayed, creating serious challenges for healthcare providers and
manufacturers. Logistics teams, engineers, and manufacturers are
coordinating alternative routes and reorganizing shipments to prevent
a wider supply-chain breakdown.

Write a complete journalistic article about this event.

STRUCTURE:
- A punchy, specific title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs explaining the disruption,
  its consequences, and the response.
- A closing illustrative quote from a fictional logistics professional
  involved in the response, introduced naturally.

TONE:
Serious, analytical, and informative.
Match Sofia's journalist persona.

FACTUAL RULES:
- Use only information explicitly stated in the event description.
- Do not introduce new actions, plans, technologies, organizations,
  locations, statistics, or consequences.
- Do not assume hospitals are experiencing shortages or
  factories have stopped production.
- Do not invent details about ships, routes, cargo handling,
  or the port's operations.
- The fictional quote must be clearly identified as illustrative.
- Do not present fictional details as verified facts.

QUOTE:
Use the fictional name Maya Alvarez, a logistics coordinator.
Her quote should communicate the importance of coordinating
shipments and keeping critical supplies moving.
Keep the quote clearly labelled as fictional and illustrative.

FORMATTING:
- Return plain text only.
- Do not use Markdown, asterisks, bold text, italics, or blockquotes.
- Separate the title, introduction, body paragraphs, and quote
  using blank lines.
- Do not include explanations or commentary.

**Satirical version prompt:**
Here is the same event, to be rewritten as dry, deadpan satire:

A powerful storm has shut down one of the region's busiest shipping
ports, leaving hundreds of containers stranded and disrupting deliveries
to several countries. Critical medical supplies and factory components
are delayed, creating serious challenges for healthcare providers and
manufacturers. Logistics teams, engineers, and manufacturers are
coordinating alternative routes and reorganizing shipments to prevent
a wider supply-chain breakdown.

Write a complete journalistic article about the same event.

STRUCTURE:
- A punchy, satirical title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs.
- A closing illustrative quote from the same fictional logistics
  professional used in the serious version, introduced naturally.

TONE:
Dry, deadpan, ironic, and subtly satirical.
Use understatement and irony to highlight the complexity of
supply chains and the challenges of logistics coordination.
Create humor through the contrast between the scale of the disruption
and the professional language used to describe it.

FACTUAL RULES:
- Preserve exactly the same underlying facts as the serious version.
- Do not introduce new actions, plans, technologies, organizations,
  locations, statistics, or consequences.
- Do not invent humorous events or operational details.
- Do not assume hospitals are experiencing shortages or
  factories have stopped production.
- Do not mock patients or people depending on medical supplies.
- The satire must come from tone and framing, not invented events.
- The fictional quote must be clearly identified as illustrative.

QUOTE:
Use the same fictional name Maya Alvarez, a logistics coordinator.
Her quote should communicate the importance of coordinating
shipments and keeping critical supplies moving, using dry,
understated humor.

FORMATTING:
- Return plain text only.
- Do not use Markdown, asterisks, bold text, italics, or blockquotes.
- Separate the title, introduction, body paragraphs, and quote
  using blank lines.
- Do not include explanations or commentary.

**What changed between the two:**

The serious prompt asks for an analytical and informative article that explains the port disruption, its impact on healthcare and manufacturing, and the response from logistics teams and engineers.

The satirical prompt covers the same event and follows the same article structure, but changes the writing style to dry, deadpan satire. It uses understatement and irony to highlight the complexity of supply-chain disruptions while keeping the underlying facts unchanged.

The main difference is the tone and presentation, not the event itself.

**3 tips for a colleague:**
1. Provide clear background information and specific event details
   so the AI understands the subject and has enough context to write
   an informative article
2.  Define the journalist's persona, target audience, and desired tone
   in the prompts to make the generated content consistent and relevant.
3. Give clear instructions about the article structure, factual accuracy,
   and output format. Review the AI-generated article to identify
   unsupported details and improve the result.
