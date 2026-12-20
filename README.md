<h1 align="center">A business definition you can act from.</h1>

<p align="center">
  Six specialist workers develop your venture's connected strategy. Your own AI does the work; you settle the decisions.
</p>

## Start

You need Python 3.11 or later. From an empty folder or your venture’s folder, run:

```sh
git clone https://github.com/LeanOS-Technologies/strategy.git workers/strategy
cd workers/strategy
```

Start Codex (`codex`) or Claude Code (`claude`) here. In Cursor, open this folder and start an agent chat.

Describe your business in the chat. For example:

> Establish the initial direction for my venture. I built an AI tool that turns meeting recordings into client reports. It's for independent consultants. I'm planning to charge $29 a month.

In our experience, Codex follows the worker instructions more consistently. Claude Code sometimes skips skills. With Claude Code, add this to your prompt:

> Always invoke the relevant skills for each task and follow their full instructions.

**For best results, use two agents.** Keep the first agent running in `workers/strategy/` and tell it:

> Coordinate the work. Give me one specialist assignment at a time and review each result before we move on.

In a second terminal, start a fresh agent in the folder the coordinator names. Each specialist has a folder under `workers/strategy/`: `venture-strategist/`, `market-strategist/`, `positioning-strategist/`, `revenue-designer/`, `offer-designer/` or `pricing-strategist/`. Paste the assignment, then bring the result back to the coordinator before starting the next specialist.

**Example output:**

```text
venture/my-venture/strategy/
├── result.html            ← opens when the run finishes
└── _candidate/
    ├── venture.md
    ├── objectives.md
    ├── segments.md
    ├── target-segments.md
    ├── opportunities.md
    ├── differentiation.md
    ├── positioning-decision.md
    ├── revenue-model.md
    ├── offer-catalogue.md
    ├── price-book.md
    ├── bet-portfolio.md
    └── focus-plan.md
```

---

The workers ask for your purpose, customers and offer, then write the first strategy documents under `venture/my-venture/strategy/_candidate/` and open the HTML result for you to read and accept.

> [!TIP]
> **Delete this README after cloning.** It is the GitHub marketing page, not part of the Strategy model. Your agent starts at [AGENTS.md](AGENTS.md). Keep [LICENSE](LICENSE).

## The questions a business needs to answer

What are you building? Whom does it serve? Why would they choose it? What do you offer, how does it earn, and what advances next?

The Strategy group puts those professional questions and their relationships in front of your AI. Its workers develop connected choices, ask for what is missing and bring the decisions to you. When a decision changes, the documents built on it are checked for agreement.

## Six specialists, one connected definition

| Specialist | The work it develops |
| --- | --- |
| [Venture strategist](venture-strategist/PROFILE.md) | Venture definition, objectives, bets, focus plan and strategy review. |
| [Market strategist](market-strategist/PROFILE.md) | Segments, target segments and opportunities. |
| [Positioning strategist](positioning-strategist/PROFILE.md) | Differentiation, positioning and category. |
| [Revenue designer](revenue-designer/PROFILE.md) | How the business earns: the revenue model. |
| [Offer designer](offer-designer/PROFILE.md) | What customers can buy: the offer catalogue. |
| [Pricing strategist](pricing-strategist/PROFILE.md) | What each offer costs: the price book. |

<details>
<summary><strong>More prompt examples</strong></summary>

Bring your purpose, customers and offer, however rough. You can also begin with one focused request, such as defining the venture or revising an offer. Adapt the business details and attach the material each prompt refers to.

**Choose a customer focus**

> For my scheduling-software venture, compare independent clinics and multi-site practices as initial customers. Use the attached interviews, product notes and operating constraints to develop a target recommendation and explain the trade-offs.

**Develop positioning**

> Our buyers compare us with spreadsheets and general booking tools. Using our product notes and customer conversations, develop a positioning proposal. Distinguish capabilities we have from those we are still planning.

**Develop offers and pricing**

> We have accepted target customers and positioning. Use those decisions and the attached cost and delivery constraints to propose our offers and pricing. Show your assumptions and the decisions I need to settle.

</details>

## Your decisions stay with you

| Step | What happens |
| --- | --- |
| **01 · Bring the brief** | Supply your direction, current material and the question you need answered. |
| **02 · Develop the work** | The relevant specialists develop their documents and expose missing inputs and decisions. |
| **03 · Check the connections** | Programs check structure, references and arithmetic; specialists check the meaning across affected documents. |
| **04 · Accept the change** | You read the candidate set and decide. Only accepted changes become current. |

Documents are Markdown files in your repository. Initial candidates live under `venture/my-venture/strategy/_candidate/`. Related work can use the accepted decisions in later sessions.

<details>
<summary><strong>Check the documents</strong></summary>

From your venture repository root:

```sh
python3 workers/strategy/.group/tools/check.py venture/my-venture/strategy
```

The checker establishes its declared structural, reference, quantity and attribution properties. It does not replace specialist judgment or your acceptance.

</details>

<details>
<summary><strong>Look inside the group</strong></summary>

- [AGENTS.md](AGENTS.md) — the group entry point, members and routing.
- [.group/contracts/](.group/contracts/) — the document contracts and their relationships.
- [.group/tools/](.group/tools/) — shared checks and views.
- Each worker's `AGENTS.md`, `PROFILE.md`, knowledge and `.claude/skills/` — its specialist methods.

The group prepares strategy and recommendations. Your business direction, acceptance and external commitments remain yours.

</details>

<details>
<summary><strong>Open the readable HTML result</strong></summary>

Your agent opens it at the end of the first run. To rebuild it later, from your venture's folder:

```sh
python3 workers/strategy/.group/tools/result_html.py venture/my-venture/strategy --candidate --open
```

The reader is one self-contained HTML file with its data, styles, scripts and fonts; it opens locally without a server or internet connection. If no browser is available, the command keeps the file and prints its path. The reader does not accept a decision, upgrade evidence or publish anything.

</details>

<details>
<summary><strong>Generate the tool guide</strong></summary>

From `workers/strategy`, run `python3 .group/tools/view.py`; the guide is `.group/view/index.html`. It reads the saved definitions and runs no venture work.

</details>

---

<p align="center">
  Put your own AI to work across the business.<br>
  <a href="https://www.leanos.tech/?src=strategy-readme#pricing">LeanOS founding tier</a>
</p>

<p align="center">
  <strong>The whole group. Free under MIT.</strong><br>
  Use it, study it, change it and share it. Your strategy documents are yours.<br>
  <a href="LICENSE">Read the licence</a>.<br><br>
  Built by <a href="https://www.leanos.tech/?src=gh-strategy">LeanOS</a> · Operating with AI
</p>
