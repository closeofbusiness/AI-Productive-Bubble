<img src="figures/hero.svg" width="100%" alt="Productive Bubbles and the AI infrastructure boom. Price paths of inputs that past booms made cheap, with AI falling about 13 times a year.">

Infrastructure booms overbuild. Sometimes the cheap capacity they leave behind founds businesses nobody planned for: fibre laid in the dot-com boom later carried Netflix and YouTube. This project asks which businesses the AI build-out could make possible **where the customer is buying something other than AI**, and turns the answers into dated forecasts that will be scored.

**[Open the interactive version](https://closeofbusiness.github.io/AI-Productive-Bubble/)** to explore the booms, the 61 ideas and the forecasts.

**Research in progress.** The forecasts are drafts until 31 January 2027. Figures are as of 16 November 2026.

## In brief

1. **History supports the idea, with limits.** In 10 of the 13 booms studied in depth, at least one new business was founded on an input the boom had made cheap *(Exhibits 1 and 2)*. Most were small. When only the shares crash and a solvent owner keeps the assets, users gain nothing: US electricity prices rose after the 1929 crash.
2. **AI has not followed the fibre route.** There has been no bust, so no AI capacity has been written down and sold cheap. What falls is the price of a fixed level of AI performance, by about 13 times a year on average, and it falls for everyone at once *(Exhibit 3)*. The pace is about 75 times a year for a level just reached and about 4.7 times two years later. Memory chips, transformers and electricians are getting more expensive.
3. **Cheap AI rarely removes what holds a business back.** Of 61 business ideas tested, 35 pass *(Exhibit 4)*. Among the first 13 ideas, wherever a business already pays, something other than AI did the work, such as a new statute, 3D printing or an app-controlled lock. AI has not yet removed the blocker that keeps the next buyer or entrant out in any case on record *(Exhibits 5 and 6)*.
4. **The forecasts can be proved wrong.** There are 160 drafts, of which 141 are live. Each live one has a probability, a date and a reference to be scored against *(Exhibits 7 and 8)*.

## 1. What past booms left behind

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/01-timeline-dark.svg">
  <img src="figures/01-timeline-light.svg" width="100%" alt="Exhibit 1. Timeline of 17 booms since 1450. 10 of the 13 booms studied in depth founded a new business on the input they had made cheap. Canals, steamships and the Insull electricity boom did not.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/02-fibre-dark.svg">
  <img src="figures/02-fibre-light.svg" width="100%" alt="Exhibit 2. US internet transit fell from $1,200 per Mbps-month in 1998 to $0.63 in 2015. Delivering a month of viewing fell from $90 in 1998 to $1.88 in 2007, against a $17.99 plan.">
</picture>

Fibre is the model case. The price fell through the level at which a new kind of customer could be served, and the subscriber bought films, not bandwidth. The value went to whoever held what stayed scarce: audience and licences.

## 2. How AI compares

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/03-speed-dark.svg">
  <img src="figures/03-speed-light.svg" width="100%" alt="Exhibit 3. Annualised price falls. Crude oil fell 14 times a year in 1859 to 1861, AI falls about 13 times a year, internet transit fell 1.5 times a year, and rail, telegraph and shipping less than 1.1 times a year.">
</picture>

Speed alone does not decide who gains. A bust can hand cheap assets to a newcomer. Cheaper AI reaches every competitor at about the same time, so the advantage goes to whoever holds the scarce piece beside it.

## 3. Screening the business ideas

An idea is admitted only if it passes three gates.

| Gate | Test |
|---|---|
| **1. Product** | The product is not AI. |
| **2. Margin** | It could not pay at the old cost: someone who is out of the market today gets in. |
| **3. Customer** | The customer is not buying AI. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/04-screen-dark.svg">
  <img src="figures/04-screen-light.svg" width="100%" alt="Exhibit 4. 35 of 61 business ideas pass the three gates. By round: 13 of 13, 2 of 5, 12 of 18, 6 of 7, 2 of 9, and 0 of 9.">
</picture>

<details>
<summary><b>The 35 ideas that pass</b></summary>

| ID | Business idea | Industry |
|---|---|---|
| K01 | One-person multinational | Wholesale and retail |
| K02 | Infill housing | Construction |
| K03 | Batch-of-one parts | Made-to-order parts, moulding and repair of machinery |
| K04 | Physical-goods micro-brands | Light consumer goods |
| K05 | Services exports | Professional, scientific, technical |
| K06 | Unstaffed shops | Wholesale and retail |
| K07 | Small clinics | Health and social care |
| K08 | Land titles | Finance and insurance |
| K09 | Regulated goods across borders | Chemicals and pharmaceuticals |
| K10 | Power overbuild | Process materials and fuels |
| K11 | Legacy part → CAD | Made-to-order parts, moulding and repair of machinery |
| K12 | Shops below today's catchment | Wholesale and retail |
| K13 | Direct primary care below today's panel | Health and social care |
| C01 | Sub-scale solar | Energy supply |
| C04 | Small-plot drone spraying | Agriculture, forestry, fishing |
| D02 | Unsigned production drawings | Professional, scientific, technical |
| D03 | Maintenance of existing software | Telecoms, IT and information services |
| D04 | Unlicensed field visit (cleaner, handyman) | Administrative and support |
| D05 | Landlord maintenance coordination | Real estate |
| D10 | First water-based EU cosmetic | Chemicals and pharmaceuticals |
| D11 | Rail spare by a non-OEM bureau | Machinery, equipment, vehicles and devices |
| D12 | Next device part number | Machinery, equipment, vehicles and devices |
| D13 | Food-contact kitchenware import | Wholesale and retail |
| D14 | Non-electric toy, one design | Light consumer goods |
| D16 | Non-radio electrical SKU | Machinery, equipment, vehicles and devices |
| D17 | Patient-matched devices | Machinery, equipment, vehicles and devices |
| D18 | Marine replacement part | Machinery, equipment, vehicles and devices |
| G01 | Unsigned bookkeeping, at the buyer's screen | Professional, scientific, technical |
| G02 | Unsigned internal drawings | Professional, scientific, technical |
| G03 | Used-machine private sale | Machinery, equipment, vehicles and devices |
| G04 | Printed lattice footwear | Light consumer goods |
| G05 | Circuit boards for non-designers | Machinery, equipment, vehicles and devices |
| G06 | Security posts | Administrative and support |
| I02 | Laser-cut sheet parts | Made-to-order parts, moulding and repair of machinery |
| I04 | Photonic multi-project-wafer cell | Machinery, equipment, vehicles and devices |

All 61, with verdicts, are in [`data/chains.csv`](data/chains.csv). The reasoning is in [`07_Chain_Register.md`](07_Chain_Register.md).

</details>

For each idea the project records the **blocker**: the cost or constraint that keeps the next buyer or entrant out, with a price and a source where one exists.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/05-blockers-dark.svg">
  <img src="figures/05-blockers-light.svg" width="100%" alt="Exhibit 5. Fourteen classes of blocker. AI has not removed the one that binds in any case on record. Statutes, app locks, 3D printing and social distribution removed some of them.">
</picture>

Blockers also come in stacks: remove one, and the next one often binds. Machine interpreting shows it. The price is no longer the problem. Quality on a business call now holds it back, and then whether the buyer will trust it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/06-interpreting-dark.svg">
  <img src="figures/06-interpreting-light.svg" width="100%" alt="Exhibit 6. Machine interpreting costs $2.04 an hour by API and $18 to $19.80 as a phone product, below the $37.50 threshold. One package costs about $150.">
</picture>

## 4. The forecasts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/07-forecasts-dark.svg">
  <img src="figures/07-forecasts-light.svg" width="100%" alt="Exhibit 7. Scatter of 141 live draft forecasts. 94 sit below their reference probability. The average probability is 25 percent against an average reference of 35 percent.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/08-calendar-dark.svg">
  <img src="figures/08-calendar-light.svg" width="100%" alt="Exhibit 8. Calendar. Forecasts lock on 31 January 2027, price checks run every two months from March 2027, first scoring is in October 2027, and 151 of 160 drafts resolve on 31 December 2028.">
</picture>

## How the evidence is checked

| Check | Result |
|---|---|
| Evidence items in the AI round found word for word on the cited page | 567 of 578 |
| Items found to be invented | 0 of 578 (10 could not be re-read because the site blocks automated access; 1 stated the same fact in other words) |
| Industry coding agreed by two AI models working blind, in the test round that passed (the fifth) | 28 of 29 cases |
| Corrections to the bubble stories this project started from | [20](01_Historic_and_Logic_Map.md#3-corrections-to-the-initial-synthesis) |

AI models do most of the reading, searching and drafting: Claude supervises, Grok finds sources and attacks the ideas, and Gemini reads long documents and codes cases independently. What a model returns is a lead until the cited page has been opened and the quoted sentence found on it. Not every figure has been re-checked this way; the rest are relayed from a model's search. A person rules on the verdicts.

## Limits

- The method screens ideas out. It cannot pick winners, and nothing here is investment advice.
- No forecast is locked yet, and verdicts are proposals until ruled on.
- Many prices come from vendors' own pages or filings and are labelled as such.
- The detailed industry test covers health care only so far.

## Read further

| If you want | Open |
|---|---|
| To explore the exhibits | [The interactive page](https://closeofbusiness.github.io/AI-Productive-Bubble/) |
| The history: 13 booms studied in depth, 9 scouted, and the rules drawn from them | [`01_Historic_and_Logic_Map.md`](01_Historic_and_Logic_Map.md), with sources in [`research/episodes/`](research/episodes) |
| Where AI lowers a general cost, and for whom | [`03_AI_Enablement_Map.md`](03_AI_Enablement_Map.md) |
| The question, the gates and the scoring rules | [`05_Mission_Statement.md`](05_Mission_Statement.md), drawn as a flow in [`06_Mission_Logic_Map.md`](06_Mission_Logic_Map.md) |
| The 61 ideas and what blocks them | [`07_Chain_Register.md`](07_Chain_Register.md) and [`08_Blocker_Register.md`](08_Blocker_Register.md) |
| The 160 draft forecasts | [`09_Forecast_Sheet.md`](09_Forecast_Sheet.md) |
| The two-monthly price check | [`10_Screen_Protocol.md`](10_Screen_Protocol.md) |
| How the search is tested for gaps, with a health care pilot | [`11_Logic_Tree_Spec.md`](11_Logic_Tree_Spec.md) |
| An audit of Gemini Deep Research as a source finder | [`04_Argon_Trust_Assessment.md`](04_Argon_Trust_Assessment.md) |
| The numbers behind the exhibits | [`data/`](data), with a guide to each file |

Every exhibit is drawn from the CSV files in `data/` by one script with no dependencies: `python3 tools/build_figures.py`. The documents also cite working files that are not in this repository.

## Licence

Copyright © 2026 the Productive Bubbles project. Text, tables and figures are licensed under [CC BY 4.0](LICENSE). Short quotations from cited sources remain under their original terms.
