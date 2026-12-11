import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

Dl = line("D", "Dd", "d", [0, 9], [11.25, 0]); Sl = line("S", "Sd", "s", [0, 1], [12, 10.6])
Q_D = lambda p: (9 - p)/0.8; Q_S = lambda p: (p - 1)/0.8
Pw, Pt = 3, 4
free = diagram("Free trade: at the world price Pw, domestic producers supply Q1, consumers buy Q2, and Q2 − Q1 is imported",
  [Dl, Sl, line("Pw", "Pw (world supply)", "x", [0, Pw], [10, Pw])], points=[pt(Q_S(Pw), Pw, "Q1", "Pw"), pt(Q_D(Pw), Pw, "Q2")],
  marks=[{"x": 5, "y": 2.4, "text": "imports"}])
tar_regions = [
  {"id": "REV", "pts": [[Q_S(Pt), Pw], [Q_D(Pt), Pw], [Q_D(Pt), Pt], [Q_S(Pt), Pt]], "fill": "b", "tag": "Revenue"},
  {"id": "PWL", "pts": [[Q_S(Pw), Pw], [Q_S(Pt), Pw], [Q_S(Pt), Pt]], "fill": "a", "tag": ""},
  {"id": "CWL", "pts": [[Q_D(Pt), Pw], [Q_D(Pw), Pw], [Q_D(Pt), Pt]], "fill": "a", "tag": ""},
  {"id": "PS", "pts": [[0, Pw], [Q_S(Pw), Pw], [Q_S(Pt), Pt], [0, Pt]], "fill": "d", "tag": "PS gain"}]
tariff = diagram("A tariff raises the domestic price from Pw to Pw + t: domestic output rises, consumption and imports fall",
  [Dl, Sl, line("Pw", "Pw", "x", [0, Pw], [10, Pw]), line("Pt", "Pw + tariff", "x", [0, Pt], [10, Pt], True)],
  points=[pt(Q_S(Pw), Pw, "Q1", "Pw"), pt(Q_S(Pt), Pt, "Q3", "Pw+t"), pt(Q_D(Pt), Pt, "Q4"), pt(Q_D(Pw), Pw, "Q2")], regions=tar_regions)
tariff_show = dict(tariff); tariff_show = {**tariff, "regions": [dict(r, shade=(r["id"] in ("REV", "PWL", "CWL"))) for r in tar_regions]}

# ---------- 4.1
n41 = [
 {"id": "why", "title": "Why countries trade", "body":
  "**International trade** is the exchange of goods and services across borders. Benefits:\n\n"
  "- **Lower prices** and **greater choice** for consumers.\n"
  "- **Specialisation** according to comparative advantage raises total output.\n"
  "- **Economies of scale**: access to larger markets lets firms produce more at lower average cost.\n"
  "- **Access to resources** a country lacks (Kazakhstan imports machinery and consumer goods; exports oil, metals, uranium and grain).\n"
  "- **Increased competition** and efficiency; transfer of **technology** and ideas.\n"
  "- A source of **foreign exchange** to buy imports and repay foreign debt."},
 {"id": "adv", "title": "Absolute and comparative advantage", "body":
  "- **Absolute advantage**: a country can produce more of a good than another country with the same resources.\n"
  "- **Comparative advantage**: a country can produce a good at a **lower opportunity cost** than another country.\n\n"
  "David Ricardo showed that even if one country has an absolute advantage in everything, **both** countries gain if each specialises in the good where its opportunity cost is lower and they trade at terms in between their opportunity costs.\n\n"
  "**Sources of comparative advantage**: differences in **factor endowments** (land, natural resources, labour, capital), technology, skills and climate.\n\n"
  "**Limitations of the theory**: it assumes no transport costs, perfect factor mobility within a country, constant costs and full employment; specialisation can make an economy vulnerable to price swings (over-dependence on oil, for example); comparative advantage can change over time (dynamic comparative advantage)."},
 {"id": "hl", "hl": True, "title": "HL: calculating opportunity costs and gains from trade", "body":
  "Example (Hypothetical data): with the same resources, Country A produces 20 tonnes of wheat or 10 machines; Country B produces 12 wheat or 12 machines.\n\n"
  "- Opportunity cost of **1 machine**: A = 20/10 = **2 wheat**; B = 12/12 = **1 wheat**. B has the comparative advantage in machines.\n"
  "- Opportunity cost of **1 wheat**: A = 10/20 = **0.5 machine**; B = 1 machine. A has the comparative advantage in wheat.\n"
  "- A specialises in wheat, B in machines. Any **terms of trade** between 1 and 2 wheat per machine benefit both.\n\n"
  "On PPC diagrams, the slope of each country's PPC shows its opportunity cost; trade lets each country consume **outside** its own PPC."},
 {"id": "wto", "title": "The World Trade Organization (WTO)", "body":
  "The **WTO** sets and enforces the rules of world trade, runs negotiations to reduce trade barriers and settles trade disputes between members. Kazakhstan became a WTO member in **2015**. Critics argue rules can favour rich countries (e.g. agricultural subsidies in high-income countries) and that negotiations have stalled since the Doha Round."},
]
t41 = [
 {"term": "International trade", "def": "The exchange of goods and services between countries."},
 {"term": "Absolute advantage", "def": "The ability of a country to produce more of a good than another country using the same resources."},
 {"term": "Comparative advantage", "def": "The ability of a country to produce a good at a lower opportunity cost than another country."},
 {"term": "Specialisation", "def": "Concentrating production on a limited range of goods in which a country has a comparative advantage."},
 {"term": "Factor endowments", "def": "The quantity and quality of factors of production (land, labour, capital) a country has."},
 {"term": "World Trade Organization (WTO)", "def": "The international organisation that sets the rules of trade, negotiates trade liberalisation and settles trade disputes."},
 {"term": "Terms of trade (in comparative advantage)", "def": "The rate at which one good is exchanged for another in trade.", "hl": True},
]
i41 = [
 multi("E-4.1-01", "Which are benefits of international trade? Choose all that apply.", [
   ("Lower prices and more choice for consumers", True, ""), ("Economies of scale for exporting firms", True, ""), ("More competition, improving efficiency", True, ""),
   ("Guaranteed protection of all domestic jobs", False, "Some domestic industries lose out to imports.")]),
 mcq("E-4.1-02", "A country has a comparative advantage in a good when:", [
   ("It can produce it at a lower opportunity cost than other countries", True, ""), ("It can produce more of it than any other country", False, "That is absolute advantage."),
   ("It exports more of it than other countries", False, ""), ("Its wages are higher", False, "")]),
 numeric("E-4.1-03", "With the same resources, Country A can produce {a1} tonnes of wheat or {a2} machines. What is A's opportunity cost of one machine, in tonnes of wheat?",
   {"a1": [10, 40, 2], "a2": [4, 20, 2]}, answer="a1/a2", tol={"abs": 0.011}, hl=True,
   solution="Giving up all wheat ({a1}) gives {a2} machines, so 1 machine costs {a1} ÷ {a2} = **{=a1/a2}** tonnes of wheat."),
 mcq("E-4.1-04", "Country A: 20 wheat or 10 machines. Country B: 12 wheat or 12 machines. Which is true?", [
   ("A should specialise in wheat and B in machines", True, "A's opportunity cost of wheat (0.5 machine) is lower than B's (1 machine)."),
   ("A should produce both goods because it has an absolute advantage in both", False, "Absolute advantage does not decide specialisation."),
   ("B should specialise in wheat", False, ""), ("No gains from trade are possible", False, "Opportunity costs differ, so both can gain.")], hl=True),
 mcq("E-4.1-05", "In the example above, which terms of trade would benefit both countries?", [
   ("1 machine for 1.5 tonnes of wheat", True, "Between B's cost (1 wheat) and A's cost (2 wheat)."), ("1 machine for 0.5 tonnes of wheat", False, "B would lose."),
   ("1 machine for 3 tonnes of wheat", False, "A would lose."), ("Any terms at all", False, "")], hl=True),
 mcq("E-4.1-06", "Which is a limitation of the theory of comparative advantage?", [
   ("It ignores transport costs and assumes factors move easily between industries", True, ""), ("It says trade makes both countries worse off", False, ""),
   ("It only applies to services", False, ""), ("It requires identical opportunity costs", False, "Gains come from different opportunity costs.")]),
]
e41 = [exam_written("E-4.1-P1a", "P1", "p1a", 10, "Paper 1 (a): gains from trade",
   "Explain how countries can gain from international trade based on comparative advantage. [10]",
   ["comparative advantage", "opportunity cost", "specialis", "production possibilit|PPC", "absolute advantage", "terms of trade|exchange", "total output|world output"],
   [check("def", "I define comparative advantage (lower opportunity cost)."), check("diag", "I show PPCs for two countries with different slopes, and consumption outside the PPC after trade."),
    check("num", "I use a numerical example to show the opportunity costs."), check("chain", "I explain specialisation → higher total output → trade at favourable terms → both consume more.")],
   "**Comparative advantage** exists when a country can produce a good at a lower **opportunity cost** than another country.\n\n"
   "Suppose (hypothetical data) Country A can produce either 20 tonnes of wheat or 10 machines, and Country B either 12 tonnes of wheat or 12 machines. A has an absolute advantage in wheat, but what matters is opportunity cost. For A, one machine costs 2 tonnes of wheat; for B, one machine costs only 1 tonne. So B has a comparative advantage in machines, and A, whose wheat costs only 0.5 machines per tonne compared with B's 1 machine, has a comparative advantage in wheat.\n\n"
   "If each country **specialises** in the good with the lower opportunity cost, total world output of both goods increases, because each good is produced where it costs least in terms of other goods given up. The countries can then trade at terms between their opportunity costs, for example 1.5 tonnes of wheat for one machine. A gets machines more cheaply than the 2 tonnes it would sacrifice at home, and B gets more wheat per machine than it could produce itself.\n\n"
   "On the PPC diagram, each country's PPC has a different slope reflecting its opportunity cost. After specialisation and trade, each country can consume a combination of goods **outside its own PPC**, which would be impossible without trade. This is the gain from trade.",
   diagram=True, defineTerm="comparative advantage")]

# ---------- 4.2
n42 = [
 {"id": "types", "title": "Types of trade protection", "body":
  "**Trade protection** means government restrictions on the free flow of international trade, usually to protect domestic producers.\n\n"
  "- **Tariff**: a tax on imported goods.\n"
  "- **Import quota**: a legal limit on the quantity of a good that can be imported.\n"
  "- **Production subsidy**: a payment to domestic producers that lowers their costs so they can compete with imports (or export subsidies).\n"
  "- **Administrative barriers**: complex customs procedures, strict health, safety or environmental standards, licensing requirements, used to make importing harder.\n"
  "- **Voluntary export restraints** and embargoes are other forms."},
 {"id": "free", "title": "The starting point: free trade", "body": "With free trade a small country can buy unlimited quantities at the world price Pw.", "diagrams": [free]},
 {"id": "tariff", "title": "Tariffs", "body":
  "A tariff raises the domestic price from Pw to Pw + t. Effects:\n\n"
  "- **Domestic producers**: produce more (Q1 → Q3), earn more; **producer surplus rises**.\n"
  "- **Consumers**: pay a higher price and buy less (Q2 → Q4); **consumer surplus falls**.\n"
  "- **Imports** fall from (Q2 − Q1) to (Q4 − Q3).\n"
  "- **Government** gains **tariff revenue** = tariff × imports.\n"
  "- **Foreign producers** sell less.\n"
  "- **Welfare loss** (two triangles): an inefficient expansion of high-cost domestic production, and lost consumption.\n"
  "- Possible **retaliation** by other countries.",
  "diagrams": [tariff_show]},
 {"id": "quota", "title": "Quotas, subsidies and administrative barriers", "body":
  "**Quota**: limits imports to a fixed quantity, so the domestic price rises above Pw. Effects are similar to a tariff, but instead of government revenue, the gain from the higher price goes to **foreign exporters or importers who hold quota licences** (quota rent).\n\n"
  "**Production subsidy**: the domestic supply curve shifts down by the subsidy; domestic output rises, imports fall, but **consumers still pay Pw** (no loss to consumers). The government pays the subsidy (opportunity cost), and there is a welfare loss from inefficient domestic production.\n\n"
  "**Administrative barriers** raise the cost and difficulty of importing, reducing imports; they raise no revenue, are hard to identify and can be disguised as safety rules."},
 {"id": "hl", "hl": True, "title": "HL: calculating the effects of a tariff", "body":
  "Using the diagram's numbers (Hypothetical data, Q in millions of units, P in $): Pw = $3, tariff = $1.\n\n"
  "- Before: domestic supply 2.5, demand 7.5, imports 5.\n"
  "- After: domestic supply 3.75, demand 6.25, imports 2.5.\n"
  "- **Tariff revenue** = $1 × 2.5 = **$2.5m**.\n"
  "- **Change in producer surplus** = area between Pw and Pw + t to the left of supply = ½ × (2.5 + 3.75) × 1 = **+$3.125m**.\n"
  "- **Change in consumer surplus** = ½ × (7.5 + 6.25) × 1 = **−$6.875m**.\n"
  "- **Welfare loss** = 6.875 − 3.125 − 2.5 = **$1.25m** (two triangles of $0.625m each)."},
]
t42 = [
 {"term": "Trade protection", "def": "Government restrictions on the free flow of international trade, usually to protect domestic producers."},
 {"term": "Tariff", "def": "A tax on imported goods."},
 {"term": "Import quota", "def": "A legal limit on the quantity of a good that may be imported."},
 {"term": "Production subsidy", "def": "A payment by the government to domestic producers that lowers their costs of production."},
 {"term": "Administrative barriers", "def": "Bureaucratic rules and standards that make importing more difficult or costly."},
 {"term": "World price", "def": "The price at which a good is traded internationally; a small country can buy any quantity at this price."},
]
i42 = [
 classify("E-4.2-01", "Which type of protection?", [("ta", "Tariff"), ("qu", "Quota"), ("su", "Subsidy"), ("ad", "Administrative barrier")], [
   ("A 20% tax on imported cars", "ta", ""), ("A limit of 50,000 tonnes of imported sugar a year", "qu", ""),
   ("Government payments to domestic steel makers", "su", ""), ("Imported food must pass very slow, costly inspections", "ad", "")]),
 area("E-4.2-02", "Click the area showing the government's **tariff revenue**.", tariff, ["REV"], "Revenue = tariff per unit × quantity imported after the tariff (Q4 − Q3)."),
 area("E-4.2-03", "Click **both** welfare-loss triangles caused by the tariff.", tariff, ["PWL", "CWL"],
   "Left triangle: inefficient high-cost domestic production. Right triangle: consumption lost because of the higher price."),
 classify("E-4.2-04", "Who gains and who loses from a tariff?", [("g", "Gains"), ("l", "Loses")], [
   ("Domestic producers", "g", "Higher price and output."), ("Domestic consumers", "l", "Higher price, less consumed."), ("The government", "g", "Tariff revenue."),
   ("Foreign exporters", "l", "Sell less."), ("Domestic firms that use the imported good as an input", "l", "Their costs rise.")]),
 mcq("E-4.2-05", "How does a quota differ from a tariff?", [
   ("A quota raises no government revenue; the extra revenue from the higher price goes to quota-holders", True, ""),
   ("A quota lowers the domestic price", False, "It raises it."), ("A quota increases imports", False, ""), ("There is no welfare loss with a quota", False, "There is.")]),
 numeric("E-4.2-06", "World price = ${pw}. A tariff of ${t} per unit is imposed. Afterwards, domestic consumers buy {qd} million units and domestic producers supply {qs} million units. Calculate tariff revenue ($ million).",
   {"pw": [2, 10, 1], "t": [0.5, 3, 0.5], "qd": [40, 80, 5], "qs": [10, 35, 5]}, answer="t*(qd-qs)", tol={"abs": 0.01}, unit="$m", hl=True,
   solution="Imports after tariff = {qd} − {qs} = {=qd-qs} million. Revenue = ${t} × {=qd-qs} = **${=t*(qd-qs)}m**."),
 mcq("E-4.2-07", "A production subsidy to domestic producers (instead of a tariff) means that consumers:", [
   ("Still pay the world price", True, "The subsidy lowers producers' costs; the market price stays at Pw."), ("Pay a higher price", False, ""), ("Cannot buy imports", False, ""), ("Pay the tariff", False, "")]),
]
e42 = [{"id": "E-4.2-P3", "paper": "P3", "hl": True, "marks": 22, "marksLabel": "Paper 3 style · HL · 22 marks", "minutes": 41,
  "title": "Paper 3 (HL): a tariff on imported sugar in Country S",
  "instructions": "Use the data to answer the calculation parts, then write the recommendation.",
  "data": {"hypothetical": True, "note": "Hypothetical data written for practice. P in $ per kg, Q in thousand tonnes.",
   "texts": [{"id": "Text A", "body": "Country S imports most of its sugar at the world price of $2 per kg. Domestic sugar-beet farmers want protection. The government is considering a tariff of $1 per kg. Sugar is also an input for local food manufacturers."}],
   "tables": [{"title": "Table 1. The domestic sugar market", "head": ["Function", "Equation"], "rows": [["Demand", "Qd = 200 − 40P"], ["Supply", "Qs = −20 + 30P"]]}]},
  "parts": [
   {"id": "a1", "label": "(a) (i)", "marks": 2, "kind": "numeric", "unit": "thousand tonnes", "prompt": "Calculate the quantity imported at the world price of $2.", "answer": 80,
    "working": "Qd = 200 − 80 = 120; Qs = −20 + 60 = 40; imports = **80** thousand tonnes."},
   {"id": "a2", "label": "(a) (ii)", "marks": 2, "kind": "numeric", "unit": "thousand tonnes", "prompt": "Calculate imports after a $1 tariff.", "answer": 10,
    "working": "At P = $3: Qd = 200 − 120 = 80; Qs = −20 + 90 = 70; imports = **10** thousand tonnes."},
   {"id": "a3", "label": "(a) (iii)", "marks": 2, "kind": "numeric", "unit": "$ thousand", "prompt": "Calculate the government's tariff revenue. (Answer in $ thousand: $ per kg × thousand tonnes × 1,000 kg.)", "answer": 10000,
    "working": "Revenue = $1 per kg × 10 thousand tonnes = $1 × 10,000,000 kg = $10,000,000 = **$10,000 thousand** ($10m)."},
   {"id": "a4", "label": "(a) (iv)", "marks": 2, "kind": "numeric", "unit": "$ thousand", "prompt": "Calculate the welfare loss of the tariff (in $ thousand).", "answer": 35000,
    "working": "Production triangle = ½ × (70 − 40) × 1 = 15; consumption triangle = ½ × (120 − 80) × 1 = 20; total = 35 ($ × thousand tonnes) = $35m = **$35,000 thousand**."},
   {"id": "a5", "label": "(a) (v)", "marks": 4, "kind": "p34", "minWords": 70, "minutes": 6,
    "prompt": "Using your answers above and Text A, comment on the view that the tariff will protect jobs in Country S.",
    "dataItems": ["40", "70", "80", "10", "35"],
    "keyTerms": ["domestic output|domestic production|domestic producers|farmers", "imports", "employment|jobs", "manufacturers|input|costs", "retaliation|exports"],
    "checklist": [check("for", "I use the data for the view: domestic output rises from 40 to 70 thousand tonnes, so farm jobs may rise."),
                  check("against", "I use Text A against it: sugar is an input for food manufacturers, whose costs rise, so jobs there may fall (and exporters may face retaliation)."),
                  check("judge", "I give a judgement on how far the view holds.")],
    "model": "The data support the view for sugar-beet farming: at the $3 tariff-inclusive price, domestic output rises from 40 to 70 thousand tonnes and imports fall from 80 to 10, so farms are likely to hire more workers. However, Text A says sugar is an input for local food manufacturers. Their costs rise by $1 per kg, which makes their products dearer and less competitive, so jobs may be lost there, and exporters could lose jobs if trading partners retaliate. The view is therefore only partly true: the tariff protects jobs in one industry, possibly at the cost of jobs in others."},
   {"id": "b", "label": "(b)", "marks": 10, "kind": "p3rec", "minWords": 350, "minutes": 20,
    "prompt": "Using the data and your knowledge of economics, recommend whether the government of Country S should impose the tariff.",
    "keyTerms": ["tariff", "consumer surplus|consumers", "producer surplus|producers|farmers", "welfare loss", "revenue", "retaliation", "input|manufacturers|costs", "alternative|subsidy"],
    "checklist": [check("rec", "I state a clear recommendation at the start."), check("data", "I use my results: imports fall from 80 to 10, revenue $10m, welfare loss $35m."),
                  check("stake", "I weigh effects on consumers, farmers, food manufacturers, government, foreign producers."),
                  check("alt", "I consider an alternative (e.g. a production subsidy, retraining, or free trade)."), check("judge", "I justify the final judgement.")],
    "model": "I recommend that Country S **does not** impose the $1 tariff; if it wants to support farmers, a smaller, time-limited production subsidy linked to efficiency improvements would be better.\n\n"
     "The tariff would raise the domestic price from $2 to $3 per kg. Domestic output would rise from 40 to 70 thousand tonnes, so farmers gain higher revenue and producer surplus, and imports would fall from 80 to only 10 thousand tonnes. The government would collect $10m in tariff revenue.\n\n"
     "However, consumers would pay 50% more for sugar and buy 40 thousand tonnes less. Local food manufacturers would face higher input costs, making their products less competitive, which could cost jobs in that industry. The total welfare loss is $35m, much larger than the $10m of revenue: society loses because high-cost domestic production replaces cheaper imports and consumption falls. Sugar exporters might also persuade their governments to retaliate against Country S's exports.\n\n"
     "A production subsidy would raise domestic output without raising the price to consumers or manufacturers, though it would cost the government money and still create some welfare loss through inefficient production. Linking support to productivity improvements and making it temporary would limit these costs.\n\n"
     "Overall, the tariff's large welfare loss and its harm to consumers and manufacturers outweigh the gains to farmers, so it should not be introduced."}]}]

# ---------- 4.3
n43 = [
 {"id": "for", "title": "Arguments for trade protection", "body":
  "- **Protecting infant industries**: new industries may need temporary protection until they grow and achieve economies of scale.\n"
  "- **National security**: strategic goods (food, energy, defence) should not depend on imports.\n"
  "- **Health, safety and environmental standards**: keeping out goods that do not meet domestic standards.\n"
  "- **Anti-dumping**: **dumping** is selling exports below their cost of production (or below the home-market price); protection can counter it.\n"
  "- **Unfair competition** from countries with very low wages or weak labour standards.\n"
  "- **Protecting domestic jobs** in industries hit by imports.\n"
  "- **Overcoming a current account deficit**.\n"
  "- **Government revenue** from tariffs (important in some low-income countries).\n"
  "- **Economic diversification**: avoiding over-specialisation in a few commodities (relevant to oil- and metal-dependent economies like Kazakhstan)."},
 {"id": "against", "title": "Arguments against trade protection", "body":
  "- **Misallocation of resources** and **welfare loss**: inefficient domestic production replaces cheaper imports.\n"
  "- **Higher prices and less choice** for consumers.\n"
  "- **Higher costs** for firms that use imported inputs, reducing their competitiveness.\n"
  "- **Retaliation** and trade wars: other countries respond with their own barriers, hurting exporters.\n"
  "- **Less competition**, so protected firms have less incentive to become efficient and innovate; infant industries may never 'grow up'.\n"
  "- **Reduced export earnings** for other countries, including developing ones.\n"
  "- Jobs saved in protected industries may be fewer than jobs lost elsewhere; protection can encourage **corruption** and lobbying."},
]
t43 = [
 {"term": "Infant industry", "def": "A new domestic industry that may need temporary protection until it is able to compete internationally."},
 {"term": "Dumping", "def": "Selling a good abroad at a price below its cost of production or below the price in the home market."},
 {"term": "Retaliation", "def": "Trade barriers imposed by a country in response to another country's protection."},
 {"term": "Trade war", "def": "A situation where countries repeatedly raise trade barriers against each other."},
]
i43 = [
 classify("E-4.3-01", "Argument for or against protection?", [("f", "For"), ("a", "Against")], [
   ("A new electronics industry needs time to reach economies of scale", "f", "Infant industry."), ("Consumers pay higher prices", "a", ""),
   ("Other countries may retaliate against our exports", "a", ""), ("Foreign firms sell below cost to drive out local producers", "f", "Anti-dumping."),
   ("Protected firms have little incentive to become efficient", "a", ""), ("Food supply should not depend on imports in a crisis", "f", "Strategic / national security.")]),
 mcq("E-4.3-02", "What is the main weakness of the infant-industry argument?", [
   ("Protection may become permanent because the industry never becomes competitive", True, ""), ("Infant industries never exist", False, ""),
   ("It always reduces government revenue", False, ""), ("It increases imports", False, "")]),
 mcq("E-4.3-03", "Dumping means:", [
   ("Selling exports below cost of production or below the home-market price", True, ""), ("Disposing of waste in another country", False, "Not the economic meaning."),
   ("Imposing a tariff", False, ""), ("Lowering the exchange rate", False, "")]),
 mcq("E-4.3-04", "Why might protecting jobs in one industry cost jobs elsewhere?", [
   ("Higher input prices and retaliation hurt other domestic firms and exporters", True, ""), ("Because protection increases imports", False, ""),
   ("Because protection lowers prices", False, ""), ("It cannot", False, "")]),
]
e43 = [exam_written("E-4.3-P1b", "P1", "p1b", 15, "Paper 1 (b): should countries protect their industries?",
   "Using real-world examples, evaluate the arguments for trade protection. [15]",
   ["trade protection|protection", "tariff", "infant industr", "dumping", "national security|strategic", "welfare loss", "retaliation", "consumers", "efficien", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define trade protection."), check("diag", "I include a tariff diagram showing price, imports and welfare loss."),
    check("args", "I explain at least three arguments for protection."), check("ex", "I use real examples with detail."),
    check("counter", "I weigh each argument against the costs: welfare loss, retaliation, inefficiency, higher input costs."), check("judge", "I reach a justified conclusion.")],
   "**Trade protection** means government restrictions on imports, such as tariffs, quotas and subsidies, to protect domestic producers.\n\n"
   "A **tariff** raises the domestic price from Pw to Pw + t. In the diagram, domestic production rises, consumption falls and imports fall, while the government earns revenue. But two triangles of **welfare loss** appear: high-cost domestic producers replace cheaper imports, and consumers lose consumption. Any argument for protection must therefore be weighed against these costs.\n\n"
   "**Infant industries.** A new industry may be unable to compete with established foreign firms that enjoy economies of scale. Temporary protection lets it grow. Several East Asian economies supported new industries this way before opening them to competition. However, protection often becomes permanent, and without competition firms have little incentive to become efficient. The argument is strongest when protection is temporary, conditional on performance and combined with exporting.\n\n"
   "**Anti-dumping.** If foreign firms sell below cost to drive out local producers, anti-dumping duties restore fair competition; WTO rules allow them. The difficulty is proving dumping, and anti-dumping cases are sometimes used as disguised protection.\n\n"
   "**Strategic industries and diversification.** Countries may want domestic food or energy supply for security, and commodity exporters such as Kazakhstan want to diversify away from oil and metals. Protection may help build new sectors, but it raises costs for consumers and firms, and other tools, such as investment in education and infrastructure, may achieve diversification more efficiently.\n\n"
   "**Protecting jobs.** Tariffs may save jobs in the protected industry, but higher input costs and **retaliation** against exports can destroy jobs elsewhere, as trade disputes between large economies have shown. [Add one verified, recent example.]\n\n"
   "**In conclusion**, some arguments, such as anti-dumping measures and temporary, conditional support for genuine infant industries, can justify limited protection. However, the general case is weak, because welfare losses, higher prices, retaliation and reduced efficiency usually outweigh the benefits; other policies normally achieve the same goals at lower cost.",
   diagram=True, defineTerm="trade protection")]

# ---------- 4.4 economic integration
n44 = [
 {"id": "forms", "title": "Forms of economic integration", "body":
  "**Economic integration** is the growing economic interdependence of countries, often through agreements that reduce trade barriers.\n\n"
  "- **Preferential trade agreement (PTA)**: lower (not zero) barriers on some goods between members.\n"
  "- **Bilateral / multilateral trade agreements**: between two / many countries.\n"
  "- **Free trade area (FTA)**: no trade barriers between members; each keeps its own barriers against non-members.\n"
  "- **Customs union**: an FTA **plus a common external tariff** against non-members.\n"
  "- **Common market**: a customs union **plus free movement of labour and capital**.\n"
  "- **Monetary union**: a common market **plus a common currency** and central bank (the eurozone).\n\n"
  "Kazakhstan is a member of the **Eurasian Economic Union (EAEU)** with Russia, Belarus, Armenia and Kyrgyzstan (since 2015): a customs union with a common external tariff and the aim of a common market for goods, services, capital and labour."},
 {"id": "trade", "title": "Trade creation and trade diversion", "body":
  "- **Trade creation**: when joining a trading bloc, production shifts from a **higher-cost** domestic producer to a **lower-cost** member country: efficiency improves.\n"
  "- **Trade diversion**: when the common external tariff makes a **low-cost non-member** dearer than a **higher-cost member**, imports switch to the member: efficiency worsens.\n\n"
  "**Benefits of trading blocs**: larger markets and economies of scale, more competition, more foreign direct investment, political cooperation, greater bargaining power in trade negotiations.\n\n"
  "**Costs**: trade diversion; loss of sovereignty over trade policy; possible loss of tariff revenue; some industries lose to competition from members; for monetary union, loss of independent monetary and exchange-rate policy."},
 {"id": "monetary", "title": "Monetary union: benefits and costs", "body":
  "**Benefits**: no exchange-rate risk or currency conversion costs between members, price transparency, more trade and investment, lower interest rates for some members.\n\n"
  "**Costs**: one interest rate for all members, even if their economies are in different situations; no exchange-rate adjustment to restore competitiveness; national fiscal policy may be constrained by union rules (as the euro-area debt crisis after 2010 showed)."},
]
t44 = [
 {"term": "Economic integration", "def": "The process by which economies become more interdependent, often through agreements that reduce trade barriers."},
 {"term": "Trading bloc", "def": "A group of countries that agree to reduce or remove trade barriers among themselves."},
 {"term": "Preferential trade agreement", "def": "An agreement giving lower trade barriers on certain goods to member countries."},
 {"term": "Free trade area", "def": "A group of countries with no trade barriers between them, each keeping its own barriers against non-members."},
 {"term": "Customs union", "def": "A free trade area with a common external tariff against non-members."},
 {"term": "Common market", "def": "A customs union with free movement of labour and capital between members."},
 {"term": "Monetary union", "def": "A common market with a single currency and a common central bank."},
 {"term": "Trade creation", "def": "A shift of production from a higher-cost producer to a lower-cost member of a trading bloc."},
 {"term": "Trade diversion", "def": "A shift of imports from a lower-cost non-member to a higher-cost member of a trading bloc."},
]
i44 = [
 match("E-4.4-01", "Match each form of integration with what it adds.", [
   ("Free trade area", "No barriers between members; own barriers to outsiders"), ("Customs union", "Common external tariff"),
   ("Common market", "Free movement of labour and capital"), ("Monetary union", "A single currency and central bank")]),
 classify("E-4.4-02", "Trade creation or trade diversion?", [("c", "Trade creation"), ("d", "Trade diversion")], [
   ("After joining a bloc, a country buys from a cheaper member instead of its own high-cost producers", "c", ""),
   ("A common external tariff makes a cheap non-member's goods dearer than a member's, so imports switch to the member", "d", "")]),
 mcq("E-4.4-03", "Which describes the Eurasian Economic Union (EAEU), of which Kazakhstan is a member?", [
   ("A customs union with a common external tariff, aiming for a common market", True, ""), ("A monetary union with a single currency", False, "Members keep their own currencies."),
   ("A simple preferential trade agreement", False, ""), ("Not a trading bloc", False, "")]),
 multi("E-4.4-04", "Which are costs of joining a monetary union? Choose all that apply.", [
   ("Loss of independent interest-rate policy", True, ""), ("No exchange-rate adjustment to restore competitiveness", True, ""),
   ("Higher currency conversion costs between members", False, "They disappear."), ("Possible limits on national budget deficits", True, "")]),
]
e44 = [exam_written("E-4.4-P1a", "P1", "p1a", 10, "Paper 1 (a): trading blocs",
   "Explain the difference between trade creation and trade diversion when a country joins a customs union. [10]",
   ["customs union", "common external tariff", "trade creation", "trade diversion", "lower-cost|higher-cost", "efficien", "tariff", "world price"],
   [check("def", "I define a customs union."), check("tc", "I explain trade creation with an example."), check("td", "I explain trade diversion with an example."),
    check("eff", "I explain the efficiency effect of each (gain vs loss)."), check("diag", "I use a diagram or clear numerical example.")],
   "A **customs union** is a group of countries that remove trade barriers between themselves and apply a **common external tariff** on imports from non-members.\n\n"
   "**Trade creation** occurs when joining the union shifts production from a higher-cost producer to a lower-cost one. Suppose (hypothetical data) a country produces cars at $20,000 and charged a $6,000 tariff on cars from a neighbour that produces them at $16,000, so the imported car cost $22,000 and domestic producers kept the market. When both join the union, the tariff disappears and buyers switch to the neighbour's $16,000 cars. Resources are now used more efficiently, consumers pay less and consumption rises. This improves welfare.\n\n"
   "**Trade diversion** occurs when the common external tariff causes imports to switch from a low-cost non-member to a higher-cost member. Suppose the country previously imported a good from a non-member at $10 plus a $2 tariff ($12), cheaper than a future partner's $11.50 plus tariff ($13.50). After joining, the partner's good enters tariff-free at $11.50, while the non-member now faces a common external tariff of $3, making its good $13. Imports switch to the partner, whose production cost ($11.50) is higher than the non-member's ($10). World resources are used less efficiently, and the government also loses tariff revenue.\n\n"
   "Whether joining a customs union raises welfare overall therefore depends on whether trade creation outweighs trade diversion.",
   defineTerm="customs union")]

# ---------- 4.5 exchange rates
fx = diagram("The market for tenge (against the US dollar): an increase in demand for tenge causes appreciation",
  [line("D", "D for ₸", "d", [0, 9], [11.25, 0]), line("D2", "D2", "d", [2, 9], [11.25, 1.6], True), line("S", "S of ₸", "s", [0, 1], [12, 10.6])],
  "Quantity of tenge", "$ per ₸", points=[pt(5, 5, "Q1", "ER1"), pt(5.8889, 5.7111, "Q2", "ER2")])
n45 = [
 {"id": "what", "title": "Exchange rates and how they are determined", "body":
  "An **exchange rate** is the price of one currency in terms of another (e.g. 1 US dollar = ₸ X).\n\n"
  "In a **floating** exchange-rate system, the rate is set by **demand and supply** of the currency in the foreign exchange market:\n\n"
  "- **Demand for tenge** comes from foreigners buying Kazakh exports (oil, metals, grain), foreign tourists in Kazakhstan, foreign direct and portfolio investment into Kazakhstan, and speculators.\n"
  "- **Supply of tenge** comes from Kazakh residents buying imports, travelling abroad, and investing abroad.\n\n"
  "**Appreciation**: the currency buys more foreign currency (rises in value). **Depreciation**: it falls in value. (Under fixed systems: **revaluation** and **devaluation**.)",
  "diagrams": [fx]},
 {"id": "causes", "title": "Causes of changes in a floating exchange rate", "body":
  "- **Foreign demand for exports**: higher world oil prices raise demand for tenge.\n"
  "- **Relative interest rates**: higher interest rates attract financial capital (\"hot money\"), raising demand for the currency.\n"
  "- **Relative inflation rates**: higher inflation makes exports less competitive, lowering demand.\n"
  "- **Investment flows**: FDI and portfolio investment.\n"
  "- **Speculation** and expectations.\n"
  "- **Remittances**, and central bank intervention (buying or selling its currency using reserves)."},
 {"id": "systems", "title": "Fixed, floating and managed systems", "body":
  "- **Floating**: set by the market. Advantages: automatic adjustment of current account imbalances, monetary policy is free to target inflation, no need for large reserves. Disadvantages: volatility and uncertainty for traders and investors.\n"
  "- **Fixed**: the central bank keeps the rate at a set level, buying or selling its currency with foreign reserves and adjusting interest rates. Advantages: certainty for trade and investment, discipline against inflation. Disadvantages: needs large reserves; monetary policy is tied to defending the rate; risk of speculative attacks.\n"
  "- **Managed float**: mostly market-determined, with occasional intervention to smooth large swings.\n\n"
  "**Kazakhstan**: the tenge moved to a free float in **August 2015**, when the National Bank adopted inflation targeting; the National Bank can still intervene to smooth sharp movements."},
 {"id": "cons", "title": "Consequences of exchange-rate changes", "body":
  "A **depreciation** of the tenge:\n\n"
  "- makes **exports cheaper** for foreigners → exports rise (good for exporters, AD);\n"
  "- makes **imports dearer** → imports fall; but **imported inflation** rises (consumer goods, inputs) → cost-push inflation;\n"
  "- may improve the **current account** (over time);\n"
  "- raises the burden of **foreign-currency debt**;\n"
  "- may raise growth and employment in export industries.\n\n"
  "An **appreciation** has the opposite effects: cheaper imports and lower inflation, but less competitive exporters and possibly a weaker current account."},
 {"id": "hl", "hl": True, "title": "HL: exchange-rate calculations", "body":
  "- **Converting**: if $1 = ₸500, then ₸1 = $1/500 = $0.002. A $40 book costs 40 × 500 = ₸20,000.\n"
  "- **Price of exports abroad**: a Kazakh good priced ₸10,000 costs 10,000 ÷ 500 = $20 in the USA. If the tenge depreciates to ₸550 = $1, it costs $18.18.\n"
  "- **% change**: from ₸500 to ₸550 per dollar, the dollar appreciated by 10% and the tenge depreciated by (1/550 − 1/500) ÷ (1/500) = −9.1%."},
]
t45 = [
 {"term": "Exchange rate", "def": "The value of one currency expressed in terms of another currency."},
 {"term": "Floating exchange rate", "def": "An exchange rate determined by the demand for and supply of the currency, without government intervention."},
 {"term": "Fixed exchange rate", "def": "An exchange rate kept at a set level by the central bank, using reserves and interest rates."},
 {"term": "Managed exchange rate", "def": "A floating exchange rate with occasional central bank intervention to limit large movements."},
 {"term": "Appreciation", "def": "A rise in the value of a currency in a floating exchange-rate system."},
 {"term": "Depreciation", "def": "A fall in the value of a currency in a floating exchange-rate system."},
 {"term": "Devaluation", "def": "A deliberate reduction in the value of a currency under a fixed exchange-rate system."},
 {"term": "Revaluation", "def": "A deliberate increase in the value of a currency under a fixed exchange-rate system."},
 {"term": "Speculation", "def": "Buying or selling currencies to profit from expected changes in exchange rates."},
 {"term": "Foreign exchange reserves", "def": "Foreign currencies held by the central bank, used to intervene in the currency market."},
]
i45 = [
 classify("E-4.5-01", "Does each event raise demand for tenge or supply of tenge?", [("d", "Demand for ₸ rises"), ("s", "Supply of ₸ rises")], [
   ("World oil prices rise and Kazakhstan exports more oil revenue", "d", ""), ("Kazakh households buy more imported cars", "s", "They sell ₸ to buy foreign currency."),
   ("The National Bank raises interest rates above foreign rates", "d", "Inflows of financial capital."), ("Kazakh firms invest abroad", "s", ""),
   ("More foreign tourists visit Almaty", "d", "")]),
 shift("E-4.5-02", "Foreign investors pour money into Kazakh government bonds after interest rates rise. (Think of the market for tenge.)", "D", "right",
   "Investors must buy tenge to buy Kazakh bonds, so demand for tenge rises: the tenge appreciates.", labels={"D": "D for ₸", "S": "S of ₸"},
   prompt="Which curve moves in the market for tenge, and which way?"),
 mcq("E-4.5-03", "A depreciation of the tenge is likely to:", [
   ("Make Kazakh exports cheaper abroad and imports dearer in Kazakhstan", True, ""), ("Lower inflation in Kazakhstan", False, "It usually raises imported inflation."),
   ("Make foreign holidays cheaper for Kazakhs", False, ""), ("Reduce the tenge cost of foreign-currency debts", False, "It raises them.")]),
 numeric("E-4.5-04", "The exchange rate is $1 = ₸{r}. A Kazakh product costs ₸{p}. Calculate its price in US dollars.",
   {"r": [440, 560, 10], "p": [5000, 50000, 1000]}, answer="p/r", tol={"abs": 0.006}, unit="$", hl=True,
   solution="Price in $ = ₸{p} ÷ {r} = **${=p/r}**."),
 numeric("E-4.5-05", "The exchange rate moves from ${a} = €1 to ${b} = €1. Calculate the percentage change in the value of the euro.",
   {"a": [0.9, 1.3, 0.05], "c": [-10, 10, 2]}, derive={"b": "round(a*(1+c/100)*1000)/1000"}, require=["c != 0"], answer="(round(a*(1+c/100)*1000)/1000 - a)/a*100", tol={"abs": 0.06}, unit="%", dp=1, hl=True,
   solution="% change = ({=b} − {a}) ÷ {a} × 100 = **{=(b-a)/a*100|1}%**. Positive = the euro appreciated against the dollar."),
 multi("E-4.5-06", "Which are advantages of a fixed exchange rate? Choose all that apply.", [
   ("Certainty for exporters, importers and investors", True, ""), ("Discipline that helps keep inflation low", True, ""),
   ("Interest rates are free to target domestic goals", False, "They must be used to defend the rate."), ("No need for foreign exchange reserves", False, "Large reserves are needed.")]),
]
e45 = [exam_written("E-4.5-P1b", "P1", "p1b", 15, "Paper 1 (b): a depreciating currency",
   "Using real-world examples, evaluate the effects of a significant depreciation of a country's currency on its economy. [15]",
   ["depreciation", "exchange rate", "exports", "imports", "inflation|imported inflation", "current account", "debt", "competitive", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define depreciation."), check("diag", "I show a currency market diagram (and/or AD/AS)."),
    check("pos", "I explain benefits: exports, AD, growth, current account."), check("neg", "I explain costs: imported inflation, foreign-currency debt, living standards."),
    check("ex", "I use a real example (e.g. the tenge in 2015)."), check("eval", "I weigh: price elasticities, time (J-curve, HL), size, reasons for depreciation."), check("judge", "Justified conclusion.")],
   "A **depreciation** is a fall in the value of a currency in a floating exchange-rate system: each unit buys less foreign currency. It occurs when demand for the currency falls or supply rises, for example when the price of a country's main export falls.\n\n"
   "**A real example.** In August 2015, after a sharp fall in oil prices, Kazakhstan moved the tenge to a free float and it lost a large share of its value against the US dollar within months. [Use verified exchange-rate figures from the National Bank of Kazakhstan.]\n\n"
   "**Benefits.** A depreciation makes exports cheaper in foreign currency and imports dearer at home. Exporters become more competitive, so exports rise and domestic consumers switch from imports to domestic goods. Net exports and AD increase, raising real GDP and employment in export and import-competing industries. Over time the current account may improve.\n\n"
   "**Costs.** Imports become more expensive, so prices of imported consumer goods and inputs rise, causing **cost-push inflation** and reducing real incomes, especially for low-income households. Firms and households with loans in foreign currency face a heavier debt burden in domestic currency, which can harm banks. Inflation in Kazakhstan rose sharply after 2015. [Use the BNS inflation figure.]\n\n"
   "**Evaluation.** The effect depends on: the **price elasticity** of demand for exports and imports (if inelastic, the current account may worsen, at least at first; HL students can refer to the Marshall–Lerner condition and the J-curve); the **composition of exports** (commodity exports priced in dollars, such as oil, do not become much more competitive); the **reason** for the depreciation (if caused by falling export prices, the depreciation helps the economy adjust); and whether the central bank prevents an inflation spiral.\n\n"
   "**In conclusion**, a depreciation helps competitiveness and can cushion an external shock, but for an economy that depends on commodity exports and imports many consumer goods, its main short-run effect may be higher inflation and lower living standards; its benefits depend on diversified exports and credible monetary policy.",
   diagram=True, defineTerm="depreciation")]

# ---------- 4.6 balance of payments
jcurve = diagram("HL: the J-curve: after a depreciation the current account first worsens, then improves",
  [curve("J", "Current account balance", "d", lambda t: -2 - 2.2*t*(2.2-t) if t < 2.2 else -2 + 1.3*(t-2.2), 0, 7.4, labelAt=[5.4, 9.2]), line("z", "", "x", [0, 4], [9.6, 4])],
  "Time", "Current account", marks=[{"x": 0.2, "y": 4.4, "text": "balance = 0", "anchor": "start"}, {"x": 5.6, "y": 1.2, "text": "depreciation happens at time 0", "anchor": "middle"}])
# shift curve up so the zero line sits at 4
jcurve["lines"][0]["pts"] = [[x, round(y + 6, 3)] for x, y in jcurve["lines"][0]["pts"]]
jcurve["lines"][0]["labelAt"] = [5.6, 9.0]
n46 = [
 {"id": "acc", "title": "The structure of the balance of payments", "body":
  "The **balance of payments (BOP)** is a record of all transactions between a country's residents and the rest of the world over a period. Inflows (credits) are +, outflows (debits) are −.\n\n"
  "**Current account**:\n\n"
  "- **Balance of trade in goods** (visible trade): exports − imports of goods.\n"
  "- **Balance of trade in services**: tourism, transport, banking, education.\n"
  "- **Income** (primary income): profits, interest and dividends on investments, and wages, received from and paid abroad. For Kazakhstan, large profit payments to foreign oil and mining investors are a big outflow.\n"
  "- **Current transfers** (secondary income): remittances, foreign aid, pensions.\n\n"
  "**Capital account**: capital transfers (debt forgiveness, migrants' transfers) and purchase/sale of non-produced, non-financial assets (patents, land for embassies). Usually small.\n\n"
  "**Financial account**: **direct investment** (FDI), **portfolio investment** (shares, bonds), other investment (loans, bank deposits) and **reserve assets** of the central bank.\n\n"
  "**Current account + capital account + financial account + errors and omissions = 0.** A current account deficit is therefore financed by a surplus on the capital and financial accounts (foreign investment or borrowing, or the use of reserves)."},
 {"id": "deficit", "title": "Current account deficits and surpluses", "body":
  "A **current account deficit** means the country spends more abroad on goods, services and income than it earns. It may be caused by strong domestic demand, an overvalued currency, low competitiveness, or falling export prices.\n\n"
  "**Consequences of a persistent deficit**: downward pressure on the exchange rate; growing foreign debt or sales of domestic assets to foreigners; higher interest rates to attract capital; possible loss of confidence. But a deficit financed by FDI that raises future productive capacity may be harmless.\n\n"
  "**Consequences of a large surplus**: appreciation pressure; accumulation of reserves (or a sovereign wealth fund, such as Kazakhstan's National Fund, which keeps much of its oil revenue in foreign assets); possible inflationary pressure; trade tensions with deficit countries."},
 {"id": "fix", "title": "Correcting a current account deficit", "body":
  "- **Expenditure-switching policies**: switch spending from imports to domestic goods: depreciation/devaluation, trade protection.\n"
  "- **Expenditure-reducing policies**: cut overall spending (and so imports) with contractionary fiscal or monetary policy; costly in output and jobs.\n"
  "- **Supply-side policies**: raise productivity and competitiveness of exports over the long run.\n\n"
  "Each has trade-offs: protection risks retaliation; depreciation brings imported inflation; deflationary policy raises unemployment."},
 {"id": "hl", "hl": True, "title": "HL: Marshall–Lerner condition and the J-curve", "body":
  "**Marshall–Lerner condition**: a depreciation improves the current account only if **PEDx + PEDm > 1** (the sum of the price elasticities of demand for exports and imports, in absolute value).\n\n"
  "**J-curve**: in the short run, export and import volumes respond slowly (contracts, habits), so demand is inelastic: the current account first **worsens** after a depreciation (each import costs more in domestic currency) before improving as volumes adjust.",
  "diagrams": [jcurve]},
]
t46 = [
 {"term": "Balance of payments", "def": "A record of all economic transactions between a country's residents and the rest of the world over a period."},
 {"term": "Current account", "def": "The part of the BOP recording trade in goods and services, income flows and current transfers."},
 {"term": "Balance of trade in goods", "def": "The value of exports of goods minus imports of goods."},
 {"term": "Capital account", "def": "The part of the BOP recording capital transfers and transactions in non-produced, non-financial assets."},
 {"term": "Financial account", "def": "The part of the BOP recording flows of direct investment, portfolio investment, other investment and reserve assets."},
 {"term": "Foreign direct investment (FDI)", "def": "Long-term investment by a firm in another country in which it gains a controlling interest, such as building a factory."},
 {"term": "Portfolio investment", "def": "Purchases of shares and bonds without gaining control of the firm."},
 {"term": "Current account deficit", "def": "When payments out of the country on the current account exceed receipts."},
 {"term": "Expenditure-switching policies", "def": "Policies that shift spending from imports to domestically produced goods."},
 {"term": "Expenditure-reducing policies", "def": "Policies that reduce total spending in the economy, including spending on imports."},
 {"term": "Marshall–Lerner condition", "def": "A depreciation improves the current account only if the sum of the price elasticities of demand for exports and imports is greater than 1.", "hl": True},
 {"term": "J-curve", "def": "The pattern in which a current account first worsens and then improves after a depreciation.", "hl": True},
]
i46 = [
 classify("E-4.6-01", "Which account of Kazakhstan's balance of payments?", [("cu", "Current account"), ("ca", "Capital account"), ("fi", "Financial account")], [
   ("Kazakhstan exports crude oil", "cu", "Trade in goods."), ("A foreign company builds a factory in Kazakhstan", "fi", "FDI."),
   ("Profits paid to the foreign owners of an oil field", "cu", "Primary income."), ("A foreign investor buys Kazakh government bonds", "fi", "Portfolio investment."),
   ("Remittances sent home by migrant workers in Kazakhstan", "cu", "Current transfers."), ("A foreign government forgives a debt", "ca", "Capital transfer."),
   ("Foreign students pay university fees in Almaty", "cu", "Trade in services.")]),
 numeric("E-4.6-02", "Exports of goods ${xg}bn, imports of goods ${mg}bn, exports of services ${xs}bn, imports of services ${ms}bn, net income {ni} and net current transfers {nt} ($bn). Calculate the current account balance.",
   {"xg": [40, 80, 5], "mg": [30, 60, 5], "xs": [5, 15, 1], "ms": [8, 20, 1], "ni": [-20, -5, 1], "nt": [-3, 3, 1]}, answer="xg-mg+xs-ms+ni+nt", tol={"abs": 0.01}, unit="$bn",
   solution="Current account = ({xg} − {mg}) + ({xs} − {ms}) + ({ni}) + ({nt}) = **${=xg-mg+xs-ms+ni+nt}bn**."),
 mcq("E-4.6-03", "If a country has a current account deficit, the BOP still balances because:", [
   ("There is a matching surplus on the capital and financial accounts (or a fall in reserves)", True, ""), ("Exports always equal imports", False, ""),
   ("The deficit is ignored", False, ""), ("The government prints money", False, "")]),
 classify("E-4.6-04", "Expenditure-switching or expenditure-reducing?", [("sw", "Switching"), ("re", "Reducing")], [
   ("Devaluing the currency", "sw", ""), ("Raising income taxes", "re", ""), ("Imposing tariffs on imports", "sw", ""), ("Raising interest rates", "re", "")]),
 mcq("E-4.6-05", "According to the Marshall–Lerner condition, a depreciation improves the current account if:", [
   ("PED for exports + PED for imports > 1", True, ""), ("Both PEDs are zero", False, ""), ("PED for exports < PED for imports", False, ""), ("Demand for imports is perfectly inelastic", False, "")], hl=True),
 mcq("E-4.6-06", "Why does the current account often worsen just after a depreciation (the J-curve)?", [
   ("Import and export volumes respond slowly, but each import immediately costs more in domestic currency", True, ""),
   ("Because exports become more expensive", False, ""), ("Because depreciation lowers inflation", False, ""), ("Because FDI falls", False, "")], hl=True),
]
e46 = [exam_written("E-4.6-P1a", "P1", "p1a", 10, "Paper 1 (a): correcting a current account deficit",
   "Explain two policies a government could use to reduce a current account deficit. [10]",
   ["current account", "deficit", "expenditure-switching", "expenditure-reducing", "depreciation|devaluation", "tariff|protection", "aggregate demand|AD", "imports", "exports"],
   [check("def", "I define the current account and a deficit."), check("p1", "I explain an expenditure-switching policy with its chain."),
    check("p2", "I explain an expenditure-reducing (or supply-side) policy with its chain."), check("diag", "I include a relevant diagram (currency market, AD/AS or tariff).")],
   "The **current account** records a country's trade in goods and services, income flows and current transfers with the rest of the world. A **deficit** means payments abroad exceed receipts.\n\n"
   "**1. Expenditure-switching: a depreciation or devaluation.** If the central bank lowers the value of the currency, for example by cutting interest rates or selling its currency, exports become cheaper in foreign currency and imports dearer at home. In the currency market diagram, a rise in the supply of the currency lowers its exchange rate. Foreign demand for exports rises and domestic consumers switch from imports to domestic goods, so export revenue rises and import spending falls, reducing the deficit, provided demand for exports and imports is sufficiently price elastic.\n\n"
   "**2. Expenditure-reducing: contractionary fiscal policy.** The government raises income taxes or cuts its spending. Households' disposable income falls, so they spend less on all goods, including imports. AD shifts left; with lower spending on imports, the current account deficit narrows. The cost is lower real GDP and higher unemployment, so this policy is usually used when the deficit comes from excessive domestic demand.\n\n"
   "In the long run, **supply-side policies** that raise productivity and the quality of exports are the most lasting way to improve competitiveness, but they take years to work.",
   diagram=True, defineTerm="current account")]

save({"id": "E-4.1", "intro": "Why countries trade, absolute and comparative advantage (HL calculations) and the role of the WTO.",
      "misconception": {"wrong": "A country that is better at producing everything gains nothing from trade.", "right": "Gains come from comparative, not absolute, advantage: if opportunity costs differ, both countries gain by specialising."},
      "notes": n41, "keyTerms": t41, "items": i41, "exam": e41})
save({"id": "E-4.2", "intro": "Tariffs, quotas, subsidies and administrative barriers, and their effects on stakeholders (HL calculations).",
      "misconception": {"wrong": "Tariffs are paid by foreign countries.", "right": "Tariffs are paid when goods enter the country, and much of the cost falls on domestic consumers and firms through higher prices."},
      "notes": n42, "keyTerms": t42, "items": i42, "exam": e42})
save({"id": "E-4.3", "intro": "The arguments for and against trade protection, and how to weigh them.",
      "misconception": {"wrong": "Protection always saves jobs overall.", "right": "It may save jobs in the protected industry but cost jobs elsewhere through higher input costs and retaliation."},
      "notes": n43, "keyTerms": t43, "items": i43, "exam": e43})
save({"id": "E-4.4", "intro": "Trading blocs from preferential agreements to monetary unions, trade creation and diversion, and the EAEU.",
      "misconception": {"wrong": "A free trade area and a customs union are the same.", "right": "A customs union adds a common external tariff against non-members; in a free trade area each member keeps its own tariffs."},
      "notes": n44, "keyTerms": t44, "items": i44, "exam": e44})
save({"id": "E-4.5", "intro": "How exchange rates are determined, fixed vs floating systems, the tenge since 2015, and the effects of exchange-rate changes.",
      "misconception": {"wrong": "If ₸ per $ goes up from 450 to 500, the tenge has appreciated.", "right": "It now takes more tenge to buy a dollar, so the tenge has depreciated."},
      "notes": n45, "keyTerms": t45, "items": i45, "exam": e45})
save({"id": "E-4.6", "intro": "The balance of payments accounts, current account deficits and surpluses, policies to correct them, and (HL) Marshall–Lerner and the J-curve.",
      "misconception": {"wrong": "A current account deficit means the balance of payments is in deficit.", "right": "The BOP always balances: a current account deficit is matched by a surplus on the capital and financial accounts."},
      "notes": n46, "keyTerms": t46, "items": i46, "exam": e46})
