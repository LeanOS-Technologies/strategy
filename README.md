<h1 align="center">A business definition you can act from.</h1>

<p align="center">
  Six specialist workers develop your venture's connected strategy. Your own AI does the work; you settle the decisions.
</p>

## Start

You need Python 3.11 or later. For the best experience, use VS Code, not the agents' desktop apps. In its terminal, run:

```sh
git clone https://github.com/LeanOS-Technologies/strategy.git
cd strategy
claude   # or codex
```

Describe your business in the chat. For example:

> Establish the initial direction for my venture. I built an AI tool that turns meeting recordings into client reports. It's for independent consultants. I'm planning to charge $29 a month.

In our experience, Codex follows the worker instructions more consistently. Claude Code sometimes skips skills. With Claude Code, add this to your prompt:

> Always invoke the relevant skills for each task and follow their full instructions.

Answer the questions. Your strategy opens in the browser for you to accept.

**Example output:**

```text
venture/{my-venture}/strategy/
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

<details>
<summary><strong>For best results, use two agents at the same time, one as coordinator and one as executor</strong></summary>

> Coordinate the work. Give me one specialist assignment at a time and review each result before we move on.

In a second terminal, start a fresh agent in the folder the coordinator names. Paste the assignment and bring the result back. Use a fresh agent for each specialist.

</details>

## Six specialists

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

**Choose a customer focus**

> For my scheduling-software venture, compare independent clinics and multi-site practices as initial customers. Use the attached interviews, product notes and operating constraints to develop a target recommendation and explain the trade-offs.

**Develop positioning**

> Our buyers compare us with spreadsheets and general booking tools. Using our product notes and customer conversations, develop a positioning proposal. Distinguish capabilities we have from those we are still planning.

**Develop offers and pricing**

> We have accepted target customers and positioning. Use those decisions and the attached cost and delivery constraints to propose our offers and pricing. Show your assumptions and the decisions I need to settle.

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
