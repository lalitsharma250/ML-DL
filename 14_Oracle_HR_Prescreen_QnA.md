# Oracle HR Prescreen — Q&A
**Role:** Forward Deployed AI Engineer · **Recruiter:** Gayathri Pamarthi

Short answers to say in your own words. Fill in everything in **[brackets]** before the call. In external conversations, refer to Amgen as "our pharma client" — don't name ZS's clients.

---

## Part 1 — The process

**Q: Was the email the HR screening?**
It was the first, written part of it. You answer the two questions and attach your résumé.

**Q: What happens next?**
A "Prescreen invite" arrives through Oracle's recruiting system. You'll create your interview badge there, by uploading a photo. The invite will say what the prescreen is — most likely a call with the recruiter, or a first interview.

**Q: What's the interview badge?**
Oracle's identity record for your interviews. It's admin, not a test.

**Q: What comes after the prescreen?**
Usually two to four rounds: coding (data structures and algorithms), Java/OOP and DBMS/OS basics, design, a deep dive into your projects, then a hiring-manager or HR discussion. It varies by team, so ask the recruiter.

**Q: How long does it take?**
About two weeks on average, but feedback can be slow. A quiet week isn't a bad sign.

---

## Part 2 — Likely HR questions, with sample answers

**Q: Tell me about yourself.**
"I'm Lalit. I graduated from IIT Dhanbad in 2025, and I'm a backend and AI engineer at ZS Associates, building LLM-powered systems for a pharma client. Three things I've built: an agentic RAG pipeline I took from 50–60 seconds down to 15–20; an OAuth-secured MCP server that three internal teams use; and an evaluation harness that turned quality review into a two-to-four-minute check. A lot of my best work has been at the boundary with the teams using my systems — debugging their integrations and keeping things dependable — which is why the Forward Deployed role appeals to me."

**Q: What do you do in your current role?**
"I build and run the retrieval and LLM systems behind our client's AI features: the RAG pipeline, search over 5M+ biomedical records, the MCP server, and the evaluation that gates changes. I own the path from retrieval quality through service code to Kubernetes deployment. Right now, I'm redesigning our ingestion pipelines and crawler."

**Q: Why are you looking for a change?**
"I've learned a lot at ZS, and I'm not leaving because of anything wrong there. I want to work directly with customers, deploying AI into their real workflows, on a platform used at enterprise scale. That's exactly what a forward deployed role is."
*Don't criticise ZS, your manager or your colleagues, and don't mention money.*

**Q: You only recently moved into the AI team. Why leave now?**
"[Your honest answer.] For example: the move into ADS took me into the AI work I wanted. This role is the next step — doing that work directly with customers."

**Q: Why Oracle?**
"Oracle is putting AI directly into the platforms enterprises already run on — the 23ai database with built-in vector search, and OCI's generative AI services. As a forward deployed engineer, I'd be building on that with customers, solving real problems at a scale I can't reach in my current role."

**Q: Why this role?**
"It matches what I do best: building production GenAI systems, and working across the line with the people who use them. I've debugged a partner team's integration from inside their own code, handed a system over to a client's development team, and coordinated a migration across three teams. Forward deployed engineering is that, as the whole job."

**Q: What do you think a forward deployed engineer does?**
"An engineer who works with customers on their problem, builds and deploys the solution in their environment, and feeds what they learn back to the product teams — part engineer, part trusted adviser."

**Q: What's your experience with GenAI?**
"Production RAG with LangGraph, including hybrid retrieval and reranking; an MCP server for agents; LLM-as-a-judge evaluation; and structured extraction from documents. On my own project, QuillFlow, I raised retrieval recall@10 from 0.72 to 0.87."

**Q: Have you worked directly with customers or clients?**
"Yes. Our work serves our pharma client's internal teams, and I work with those teams directly. For example, when one of them was sure our API was blocking their users, I got on a call and went through their code with them; we found the issue in their integration in one call. I also led parts of the knowledge transfer when the client's own developers took over one of our systems."

**Q: Have you used OCI or Oracle Database 23ai?**
"Not hands-on yet. I've built on Google's Vertex AI and done proof-of-concepts on Amazon Bedrock, Google Agent Space and Databricks Genie, so I'm used to picking up a new cloud AI stack quickly. I've been reading about 23ai's vector search and OCI's generative AI services."
*Honest beats overclaiming.*

**Q: Tell me about a calculated risk.** *(You've already answered this in writing — keep it consistent.)*
"A few users were locked out because their AD group names had special characters our lookup wasn't escaping. I chose a proper fix over a quick rename, because only a few people were affected and the real fix was quick to ship. I also audited every group lookup in the codebase, and added a test so that class of bug can't come back."

**Q: Your biggest accomplishment?** *(Also already answered.)*
"Placing in the top 20 of 5,000+ in ZS's company-wide ADS Hackathon. I wanted to move into AI work and decided to earn it with something I'd built — that's how I got into the ADS team."

**Q: What are your strengths?**
"I understand a problem end to end before building, I fix whole classes of bugs rather than single instances, and I decide on evidence — measuring before switching."

**Q: What's a weakness?**
"[A real weakness you're working on, plus the specific thing you're doing about it.]"

**Q: Why should we hire you?**
"I've built and run production GenAI systems, I work well across team and client boundaries, and I learn new stacks quickly. That's the mix this role needs."

**Q: What's your current CTC?**
"[₹15 LPA — or the revised figure, once your revision is confirmed in writing.]"
*Be exact; payslips may be checked.*

**Q: What's your expected CTC?**
First, ask: "Could you share the range for this role and level?"
If they press: "Based on the role and market data, I'm looking for around ₹[X] LPA, and I'm flexible on the structure."
*Reference points: Levels.fyi's median for Oracle IC-2 data scientists in India is about ₹34L, and for Bengaluru software engineers at IC-1 about ₹27L. These are self-reported figures, so treat them as a guide.*

**Q: What's your notice period?**
"[Your notice period at ZS.]" Add: "I can discuss an earlier date if needed."

**Q: Are you open to the location, and to working from the office?**
"[Your real answer — Bengaluru, Hyderabad, or relocation.]"

**Q: Are you comfortable travelling to customer sites?**
"[Your real answer.]"

**Q: Are you interviewing elsewhere?**
"[Honest and brief — e.g., 'I'm exploring a few opportunities, but this role is a strong fit.']"

**Q: When can you start?**
"After my notice period of [X]. I'd try to make it earlier if possible."

---

## Part 3 — Questions to ask the recruiter

- Which team is this — Customer Success Services, or OCI?
- What level is the role?
- How many interview rounds are there, and what does each cover?
- Is it office-based or hybrid, and where?
- How much customer travel is involved?
- What's the timeline for the next steps?

---

## Part 4 — Quick facts to keep in front of you

| | |
|---|---|
| RAG pipeline | 50–60s → 15–20s (about 3×) |
| MCP server | OAuth-secured, used by 3 internal teams, per-client rate limiting |
| Search | Hybrid semantic and keyword search over 5M+ biomedical records |
| Evaluation harness | About 30 golden queries, runs in 2–4 minutes, gates retrieval and prompt changes |
| QuillFlow | Recall@10 0.72 → 0.87; repeat queries about 9s → under 1s |
| Hackathon | Top 20 of 5,000+ (top 0.4%) |
| Competitive programming | LeetCode Knight, 750+ problems; CodeChef 1600+ |

---

## Part 5 — Don'ts

- Don't say "load shedding", and don't claim the harness caught specific regressions.
- Don't claim hands-on OCI or 23ai experience.
- Don't name ZS's clients.
- Don't criticise ZS.
- Don't give a salary number before asking for their range.
