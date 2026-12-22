<h1 align="center">A business definition you can act from.</h1>

<p align="center">
  Six specialist workers develop your venture's connected strategy. Your own AI does the work; you settle the decisions.
</p>

## Start

You need Python 3.11 or later and Codex or Claude Code, in a terminal or in VS Code.

**1. Get the group.**

```sh
git clone https://github.com/LeanOS-Technologies/strategy.git
cd strategy
```

**2. Start your agent in this folder.** Run `codex` or `claude`, or open the folder in VS Code and start the agent there. This folder is the agent: it reads [AGENTS.md](AGENTS.md) and brings in the specialists your request needs.

**3. Describe your business.** For example:

> Establish the initial direction for my venture. I built an AI tool that turns meeting recordings into client reports. It's for independent consultants. I'm planning to charge $29 a month.

With Claude Code, add this line, because it sometimes skips skills:

> Always invoke the relevant skills for each task and follow their full instructions.

**4. Answer its questions and read the result.** The agent asks for your purpose, customers and offer, writes the first strategy documents and opens them as one HTML page for you to read and accept.

### Where everything is

```text
strategy/                      ← start your agent here
├── AGENTS.md                  ← what your agent reads first
├── venture-strategist/        ← the six specialists
├── market-strategist/
├── positioning-strategist/
├── revenue-designer/
├── offer-designer/
├── pricing-strategist/
└── venture/                   ← your work, created on the first run
    └── my-venture/strategy/
        ├── result.html        ← the page you read
        └── _candidate/        ← proposed documents, until you accept them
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

### For the best results, use two agents

One agent is enough to start. With two, one coordinates and reviews while the other does the specialist work.

1. Tell the agent in `strategy/`:

   > Coordinate the work. Give me one specialist assignment at a time and review each result before we move on.

2. Open a second terminal in the specialist folder it names, such as `strategy/market-strategist/`, and start a fresh agent there.
3. Paste the assignment. When it finishes, bring the result back to the coordinator, then start the next specialist with a fresh agent.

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

From the `strategy` folder:

```sh
python3 .group/tools/check.py venture/my-venture/strategy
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

Your agent opens it at the end of the first run. To rebuild it later, from the `strategy` folder:

```sh
python3 .group/tools/result_html.py venture/my-venture/strategy --candidate --open
```

The reader is one self-contained HTML file with its data, styles, scripts and fonts; it opens locally without a server or internet connection. If no browser is available, the command keeps the file and prints its path. The reader does not accept a decision, upgrade evidence or publish anything.

</details>

<details>
<summary><strong>Open the tool guide</strong></summary>

Open `.group/view/index.html` in your browser to see the specialists, documents and rules on one page. If you change the group, run `python3 .group/tools/view.py` to rebuild it.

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
