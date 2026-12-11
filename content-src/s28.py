import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

def L(id, label, color, p1, p2, dash=False):
    d = {"id": id, "label": label, "color": color, "pts": [p1, p2]}
    if dash: d["dash"] = True
    return d

AX = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Costs, benefits"}
# Negative production externality: MPB = MSB: P = 9 - 0.8Q; MPC: 1 + 0.8Q; MSC: 3 + 0.8Q.
neg_prod = {**AX, "title": "Negative production externality",
  "lines": [L("D", "MPB = MSB", "d", [0, 9], [11.25, 0]), L("S", "MPC", "s", [0, 1], [12, 10.6]), L("MSC", "MSC", "s", [0, 3], [9, 10.2], True)],
  "points": [{"x": 5, "y": 5, "xTick": "Qm", "yTick": "Pm"}, {"x": 3.75, "y": 6, "xTick": "Qopt", "yTick": "Popt"}],
  "regions": [{"id": "WL", "pts": [[3.75, 6], [5, 7], [5, 5]], "tag": "W"}, {"id": "X", "pts": [[0, 3], [0, 1], [3.75, 4], [3.75, 6]], "tag": "X"},
              {"id": "Y", "pts": [[3.75, 6], [5, 5], [3.75, 4]], "tag": "Y"}],
  "alt": "MSC above MPC; market output Qm greater than optimum Qopt; welfare loss triangle W"}
neg_prod_shaded = {**neg_prod, "regions": [dict(neg_prod["regions"][0], shade=True, fill="b", tag="WL")]}
# Negative consumption externality: MPB: 9 - 0.8Q, MSB: 7 - 0.8Q, MPC = MSC: 1 + 0.8Q.
neg_cons = {**AX, "title": "Negative consumption externality (demerit good)",
  "lines": [L("D", "MPB", "d", [0, 9], [11.25, 0]), L("MSB", "MSB", "d", [0, 7], [8.75, 0], True), L("S", "MPC = MSC", "s", [0, 1], [12, 10.6])],
  "points": [{"x": 5, "y": 5, "xTick": "Qm"}, {"x": 3.75, "y": 4, "xTick": "Qopt"}],
  "regions": [{"id": "WL", "pts": [[3.75, 4], [5, 5], [5, 3]], "tag": "W"}, {"id": "Y", "pts": [[3.75, 4], [3.75, 6], [5, 5]], "tag": "Y"}],
  "alt": "MSB below MPB; market output Qm greater than Qopt; welfare loss W"}
neg_cons_shaded = {**neg_cons, "regions": [dict(neg_cons["regions"][0], shade=True, fill="b", tag="WL")]}
# Positive production externality: MSC = MPC - 2: -1 + 0.8Q.
pos_prod = {**AX, "title": "Positive production externality",
  "lines": [L("D", "MPB = MSB", "d", [0, 9], [11.25, 0]), L("S", "MPC", "s", [0, 1], [12, 10.6]), L("MSC", "MSC", "s", [1.25, 0], [12, 8.6], True)],
  "points": [{"x": 5, "y": 5, "xTick": "Qm"}, {"x": 6.25, "y": 4, "xTick": "Qopt"}],
  "regions": [{"id": "WL", "pts": [[5, 5], [5, 3], [6.25, 4]], "shade": True, "fill": "b", "tag": "WL"}],
  "alt": "MSC below MPC; market output Qm less than Qopt; welfare loss"}
# Positive consumption externality: MSB = MPB + 2: 11 - 0.8Q.
pos_cons = {**AX, "title": "Positive consumption externality (merit good)",
  "lines": [L("D", "MPB", "d", [0, 9], [11.25, 0]), L("MSB", "MSB", "d", [0, 11], [13.75, 0], True), L("S", "MPC = MSC", "s", [0, 1], [12, 10.6])],
  "points": [{"x": 5, "y": 5, "xTick": "Qm"}, {"x": 6.25, "y": 6, "xTick": "Qopt"}],
  "regions": [{"id": "WL", "pts": [[5, 7], [5, 5], [6.25, 6]], "tag": "W"}, {"id": "Y", "pts": [[5, 5], [6.25, 6], [6.25, 4]], "tag": "Y"}],
  "alt": "MSB above MPB; market output Qm less than Qopt; welfare loss W"}
pos_cons_shaded = {**pos_cons, "regions": [dict(pos_cons["regions"][0], shade=True, fill="b", tag="WL")]}
pigou = {**AX, "title": "A Pigouvian tax equal to the external cost moves output to Qopt",
  "lines": [L("D", "MPB = MSB", "d", [0, 9], [11.25, 0]), L("S", "MPC", "s", [0, 1], [12, 10.6]), L("MSC", "MSC = MPC + tax", "s", [0, 3], [9, 10.2], True)],
  "points": [{"x": 5, "y": 5, "xTick": "Qm"}, {"x": 3.75, "y": 6, "xTick": "Qopt", "yTick": "P1"}],
  "marks": [{"x": 8.2, "y": 6.2, "text": "tax", "anchor": "start"}], "alt": "Tax shifts MPC up to MSC"}

notes = [
 {"id": "intro", "title": "Market failure and allocative efficiency", "body":
  "**Market failure** is the failure of the market to allocate resources efficiently. The market is **allocatively efficient** when it produces the quantity at which **marginal social benefit (MSB) = marginal social cost (MSC)**: the benefit to society of the last unit equals its cost to society.\n\n"
  "Symbols used in this topic:\n\n"
  "- **MPB** (marginal private benefit): the benefit to the consumer of one more unit. The demand curve.\n"
  "- **MPC** (marginal private cost): the cost to the producer of one more unit. The supply curve.\n"
  "- **MSB** = MPB + any external benefit; **MSC** = MPC + any external cost.\n"
  "- **Qm**: the quantity the market produces (MPB = MPC). **Qopt**: the socially optimal quantity (MSB = MSC).\n\n"
  "An **externality** is a cost or benefit that falls on a **third party**, someone outside the transaction, and is not reflected in the price. When there is an externality, MPB ≠ MSB or MPC ≠ MSC, so Qm ≠ Qopt and there is a **welfare loss**."},
 {"id": "negprod", "title": "Negative production externalities", "body":
  "Production imposes external costs on third parties: a factory polluting a river harms fishers downstream; a coal power station harms the health of nearby residents. Because the firm does not pay these costs, **MSC lies above MPC** by the external cost per unit.",
  "diagrams": [neg_prod_shaded],
  "after": "The market produces Qm where MPB = MPC. The optimum is Qopt where MSB = MSC. Between Qopt and Qm, each unit costs society more (MSC) than it is worth (MSB): there is an **overallocation of resources** and the shaded triangle is the **welfare loss**. The market price Pm is too low because it ignores the external cost."},
 {"id": "negcons", "title": "Negative consumption externalities and demerit goods", "body":
  "Consumption imposes external costs: smoking harms people nearby; driving adds to congestion and pollution; excessive alcohol consumption leads to accidents and health-care costs. **MSB lies below MPB** by the external cost.",
  "diagrams": [neg_cons_shaded],
  "after": "The market overconsumes: Qm > Qopt, with a welfare loss. **Demerit goods** are goods that are harmful to consumers and are overconsumed when left to the market, often because consumers lack information or underestimate long-run harm (cigarettes, alcohol, sugary drinks). They usually also create negative consumption externalities."},
 {"id": "pos", "title": "Positive externalities and merit goods", "body":
  "**Positive production externality**: production creates benefits for third parties (a firm trains workers who later join other firms; research spills over). **MSC lies below MPC**. **Positive consumption externality**: consumption benefits others (vaccination protects others; education raises productivity and civic life). **MSB lies above MPB**.",
  "diagrams": [pos_cons_shaded, pos_prod],
  "after": "In both cases the market **underproduces**: Qm < Qopt, an **underallocation of resources**, with a welfare loss. **Merit goods** (education, health care, vaccinations) are goods that benefit the consumer and society but are underconsumed when left to the market, often because of low incomes or a lack of information about their benefits."},
 {"id": "policy-neg", "title": "Policies to correct negative externalities", "body":
  "- **Pigouvian (indirect) tax**: a tax equal to the external cost shifts MPC up to MSC, so output falls to Qopt. A **carbon tax** is a Pigouvian tax per tonne of carbon dioxide emitted. Strengths: market-based, raises revenue, gives firms an incentive to cut pollution. Limits: hard to measure the external cost in money; inelastic demand limits the fall in quantity; can be regressive; firms may relocate.\n"
  "- **Tradable permits (cap and trade)**: the government sets a total cap on emissions, issues permits, and lets firms trade them. Firms that can cut pollution cheaply sell permits; others buy. Strengths: the quantity of pollution is fixed by the cap; cuts happen where they are cheapest. Limits: setting the cap; permits given away free can be too many, so the price collapses; monitoring.\n"
  "- **Legislation and regulation**: bans, limits, standards (command and control). Simple and certain, but no incentive to do better than the limit, and costly to enforce.\n"
  "- **Education and awareness**: shifts MPB towards MSB for demerit goods. Cheap and lasting, but slow and uncertain.\n"
  "- **Nudges (HL)**: changing choice architecture.",
  "diagrams": [pigou],
  "example": {"title": "Emissions trading: the EU and Kazakhstan", "body": "The EU Emissions Trading System has operated since 2005 as the largest cap-and-trade scheme. Kazakhstan launched its own emissions trading system in 2013 for large emitters in energy and industry; it was suspended in 2016–2017 and resumed in 2018. In both, early over-allocation of free permits kept permit prices low, which weakened the incentive to cut emissions.", "source": "International Carbon Action Partnership (ICAP), ETS factsheets for the EU and Kazakhstan"}},
 {"id": "policy-pos", "title": "Policies for positive externalities and merit goods", "body":
  "- **Subsidies**: to producers (shift MPC down) or consumers, raising output towards Qopt. Costly, with an opportunity cost.\n"
  "- **Direct government provision**: free state schools, public vaccination programmes, financed by taxes.\n"
  "- **Legislation**: compulsory schooling, compulsory vaccination.\n"
  "- **Advertising and information**: shifts MPB up towards MSB.\n\n"
  "Evaluation always asks: how big is the externality (hard to measure), what does the policy cost, who pays and who benefits, and what happens in the long run."},
 {"id": "cpr", "title": "Common pool resources and sustainability", "body":
  "**Common pool resources** (common access resources) are **rivalrous** (one person's use reduces what is left for others) but **non-excludable** (it is hard to stop people using them): fishing grounds, forests, grazing land, groundwater, clean air.\n\n"
  "The **tragedy of the commons**: each user gains the full benefit of using more of the resource but bears only a small share of the cost of its depletion, so the resource is overused and may be destroyed. This threatens **sustainability**: meeting present needs without compromising the ability of future generations to meet theirs. The use of fossil fuels is also a negative production externality that affects a global common resource, the atmosphere.\n\n"
  "**Responses**: legislation (quotas, fishing seasons, protected areas); Pigouvian and carbon taxes; tradable permits; **collective self-governance** (users agree and enforce their own rules, as Elinor Ostrom documented for many local commons); **international agreements**, needed because many common resources cross borders but are hard to enforce because each country is tempted to free ride; subsidies for clean technologies; education.",
  "example": {"title": "Kazakhstan: the North Aral Sea", "body": "Diverting the Amu Darya and Syr Darya rivers for irrigation from the 1960s shrank the Aral Sea and destroyed its fisheries: a common pool resource overused for agriculture. In 2005 Kazakhstan completed the Kok-Aral dam, built as part of a World Bank-supported project, which raised the water level of the northern part of the sea and allowed fishing to recover. It shows both the tragedy of the commons and that targeted intervention can restore part of a resource.", "source": "World Bank, Syr Darya Control and Northern Aral Sea Project (Phase 1) documents"}},
 {"id": "calc", "hl": True, "title": "HL: calculating welfare loss", "body":
  "Welfare loss from an externality is the area of a **triangle**: ½ × base × height.\n\n"
  "- **Base** = the difference between the market quantity and the optimal quantity, |Qm − Qopt|.\n"
  "- **Height** = the vertical gap between the social and private curve at Qm (the external cost or benefit per unit there).\n\n"
  "**Worked example (Hypothetical data):** MPB: P = 90 − Q; MPC: P = 10 + Q; external cost of 20 per unit, so MSC: P = 30 + Q.\n"
  "Qm: 90 − Q = 10 + Q → Qm = 40. Qopt: 90 − Q = 30 + Q → Qopt = 30.\n"
  "Welfare loss = ½ × (40 − 30) × 20 = **100**.\n\n"
  "Read values off the diagram carefully, and always state the units."},
]

keyTerms = [
 {"term": "Market failure", "def": "The failure of the market to allocate resources efficiently, so that the quantity produced is not where MSB = MSC."},
 {"term": "Allocative efficiency", "def": "Producing the combination of goods most wanted by society: the quantity at which marginal social benefit equals marginal social cost."},
 {"term": "Externality", "def": "A cost or benefit of production or consumption that falls on a third party and is not reflected in the market price."},
 {"term": "Marginal social cost (MSC)", "def": "The cost to society of producing one more unit: marginal private cost plus any external cost."},
 {"term": "Marginal social benefit (MSB)", "def": "The benefit to society of consuming one more unit: marginal private benefit plus any external benefit."},
 {"term": "Welfare loss", "def": "The loss of social surplus when output is not at the socially optimal quantity."},
 {"term": "Demerit good", "def": "A good that is harmful to consumers and is overconsumed when left to the market."},
 {"term": "Merit good", "def": "A good that benefits consumers and society but is underconsumed when left to the market."},
 {"term": "Pigouvian tax", "def": "A tax designed to correct a negative externality, ideally equal to the external cost per unit."},
 {"term": "Tradable permits", "def": "Permits to emit a set quantity of pollution, issued under a total cap, which firms may buy and sell."},
 {"term": "Common pool resource", "def": "A resource that is rivalrous but non-excludable, so it tends to be overused (e.g. fisheries, forests)."},
 {"term": "Tragedy of the commons", "def": "The overuse and depletion of a common pool resource because each user ignores the cost their use imposes on others."},
 {"term": "Sustainability", "def": "Using resources to meet present needs without compromising the ability of future generations to meet their own needs."},
 {"term": "Collective self-governance", "def": "Users of a common resource agree, monitor and enforce their own rules for its use."},
]

items = [
 classify("E-2.8-01", "Classify each externality.", [("np", "Negative production"), ("nc", "Negative consumption"), ("pp", "Positive production"), ("pc", "Positive consumption")], [
   ("A cement plant releases dust onto nearby farms", "np", "The cost arises from production and falls on farmers."),
   ("A neighbour plays loud music late at night", "nc", "The cost arises from consumption and falls on neighbours."),
   ("A firm trains workers who later move to other firms", "pp", "Production of training creates benefits for other firms."),
   ("A child is vaccinated against measles", "pc", "Consumption protects others from infection."),
   ("Beekeepers' bees pollinate a nearby orchard", "pp", "The beekeeper's production benefits the orchard owner."),
   ("Drivers add to congestion at rush hour", "nc", "Each extra car slows others down.")]),
 mcq("E-2.8-02", "With a negative production externality, which is true?", [
   ("MSC > MPC, and the market overproduces", True, "Firms ignore the external cost, so they produce beyond Qopt."),
   ("MSB > MPB, and the market underproduces", False, "That describes a positive consumption externality."),
   ("MSC < MPC, and the market overproduces", False, "MSC is above MPC when there are external costs."),
   ("The market is allocatively efficient", False, "Qm ≠ Qopt, so it is not.")]),
 area("E-2.8-03", "Click the **welfare loss** caused by this negative production externality.", neg_prod, ["WL"],
   "The welfare loss is the triangle between Qopt and Qm, bounded by MSC above and MSB (= MPB) below: these units cost society more than they are worth."),
 area("E-2.8-04", "Click the **welfare loss** caused by this negative consumption externality.", neg_cons, ["WL"],
   "Between Qopt and Qm, MSB is below MSC (= MPC), so each extra unit is worth less to society than it costs: the triangle bounded by MSC above and MSB below."),
 area("E-2.8-05", "Click the **welfare loss** caused by this positive consumption externality.", pos_cons, ["WL"],
   "Here the market under-produces: units between Qm and Qopt would be worth more to society (MSB) than they cost (MSC), but are not produced. The welfare loss is the triangle between Qm and Qopt, bounded by MSB above and MSC below."),
 mcq("E-2.8-06", "A Pigouvian tax set equal to the external cost per unit of a negative production externality will:", [
   ("Shift MPC up to MSC, so output falls to the socially optimal level", True, "The firm now pays the full social cost of production."),
   ("Shift MPB down to MSB", False, "A tax on producers acts on costs, not on benefits."),
   ("Eliminate the pollution completely", False, "It cuts output to Qopt, where some pollution remains: the optimal amount is not zero."),
   ("Shift MSC down to MPC", False, "MSC does not move: the tax raises private cost.")]),
 shift("E-2.8-07", "The government runs a successful campaign showing the long-term health risks of vaping (a demerit good). Think of the demand (MPB) curve for vapes.", "D", "left",
   "Better information lowers consumers' perceived benefit, so demand (MPB) shifts left towards MSB, cutting consumption towards Qopt.",
   labels={"D": "D = MPB", "S": "S = MPC"}),
 multi("E-2.8-08", "Which are features of a common pool resource? Choose all that apply.", [
   ("Rivalrous: one person's use reduces the amount left for others", True, "Fish caught by one boat cannot be caught by another."),
   ("Non-excludable: it is hard to prevent people from using it", True, "Anyone can fish in open waters."),
   ("Non-rivalrous", False, "That is a feature of a public good (2.9), not a common pool resource."),
   ("Always owned by the government", False, "Ownership is not the issue: the problem is open access."),
   ("Likely to be overused without rules", True, "This is the tragedy of the commons.")]),
 match("E-2.8-09", "Match each policy to its main weakness.", [
   ("Carbon tax", "Hard to put a money value on the external cost"),
   ("Tradable permits", "Too many free permits make the permit price collapse"),
   ("Ban or emission limit", "No incentive to cut pollution below the limit"),
   ("Education campaign", "Slow and uncertain effect on behaviour"),
   ("International agreement", "Countries are tempted to free ride on others' cuts")]),
 mcq("E-2.8-10", "Why is a cap-and-trade scheme said to reduce pollution at the lowest total cost?", [
   ("Firms that can cut emissions cheaply do so and sell permits to firms for which cutting is expensive", True, "Cuts happen where they cost least, while the cap fixes total emissions."),
   ("Because permits are always free", False, "Permits can be auctioned; free allocation does not lower the cost of cutting pollution."),
   ("Because the government sets each firm's emissions", False, "That describes command and control."),
   ("Because it raises more revenue than a tax", False, "Revenue does not determine the cost of cutting emissions.")]),
 mcq("E-2.8-11", "Education is a merit good with positive consumption externalities. Without intervention, the market will:", [
   ("Underprovide it: Qm < Qopt", True, "Consumers ignore the external benefits, so MPB < MSB."),
   ("Overprovide it: Qm > Qopt", False, "Overprovision happens with external costs."),
   ("Provide exactly Qopt", False, "Only if there are no externalities."),
   ("Provide none at all", False, "Private schools exist: the market provides some, just too little.")]),
 classify("E-2.8-12", "Is each policy mainly market-based or government regulation (command and control)?", [("mkt", "Market-based"), ("reg", "Regulation")], [
   ("A carbon tax of $50 per tonne", "mkt", "It changes the price and leaves the choice to firms."),
   ("A ban on single-use plastic bags", "reg", "It forbids the product."),
   ("Tradable emission permits", "mkt", "Firms trade permits at a market price."),
   ("A legal limit on factory emissions", "reg", "A rule enforced by inspection and fines."),
   ("A subsidy for electric cars", "mkt", "It lowers the price.")]),
 numeric("E-2.8-13", "Marginal private benefit is **P = {a} − Q** and marginal private cost is **P = {c} + Q**. Production creates an external cost of **{e}** per unit, so MSC is P = {=c+e|0} + Q.",
   {"a": [80, 120, 10], "c": [10, 30, 10], "e": [6, 20, 2]},
   derive={"qm": "(a - c)/2", "qo": "(a - c - e)/2"},
   parts=[{"label": "Market quantity, Qm", "answer": "qm"}, {"label": "Socially optimal quantity, Qopt", "answer": "qo"},
          {"label": "Welfare loss", "answer": "0.5*(qm - qo)*e"}],
   solution="Qm: {a} − Q = {c} + Q → Q = **{=qm}**. Qopt: {a} − Q = {=c+e|0} + Q → Q = **{=qo}**. Welfare loss = ½ × ({=qm} − {=qo}) × {e} = **{=0.5*(qm-qo)*e}**.", hl=True),
 numeric("E-2.8-14", "In a market with a positive consumption externality, the market quantity is {qm} thousand units and the optimal quantity is {qo} thousand units. The external benefit per unit at the market quantity is ${e}. Calculate the welfare loss in $ thousand.",
   {"qm": [20, 60, 5], "gap": [5, 20, 5], "e": [2, 10, 1]}, derive={"qo": "qm + gap"}, answer="0.5*gap*e",
   solution="Welfare loss = ½ × (Qopt − Qm) × external benefit per unit = ½ × {gap} × {e} = **{=0.5*gap*e}** ($ thousand).", hl=True),
 mcq("E-2.8-15", "Why are international agreements on climate change difficult to make work?", [
   ("Each country gains from others' cuts whether or not it cuts its own emissions, so countries are tempted to free ride", True, "The atmosphere is a global common resource: benefits of cuts are shared, costs are national."),
   ("Because carbon emissions have no external costs", False, "Emissions are a major negative externality."),
   ("Because the market already produces the optimal level of emissions", False, "It does not: the external cost is ignored."),
   ("Because only one country emits carbon", False, "Emissions come from every country.")]),
]

exam = [
 {"id": "E-2.8-P1a", "paper": "P1", "kind": "p1a", "marks": 10, "minutes": 20, "minWords": 250, "diagram": True,
  "title": "Paper 1 (a): demerit goods and market failure",
  "prompt": "Explain why the consumption of demerit goods leads to market failure. [10]",
  "keyTerms": ["demerit good", "negative consumption externality|negative externality|external cost", "marginal private benefit|MPB", "marginal social benefit|MSB", "marginal social cost|MSC|MPC", "overconsumption|overallocation|overconsumed", "allocative efficiency|allocatively efficient", "welfare loss"],
  "defineTerm": "demerit good",
  "checklist": [check("def", "I define demerit goods and market failure."),
                check("diag", "My diagram shows MPB above MSB, MPC = MSC, Qm > Qopt and the welfare loss."),
                check("why", "I explain why consumers overconsume: they ignore external costs and/or lack information about harm to themselves."),
                check("ae", "I explain why Qm is not allocatively efficient (MSB < MSC for units between Qopt and Qm).")],
  "model":
  "**Market failure** occurs when the market fails to allocate resources efficiently. **Demerit goods**, such as cigarettes or alcohol, are goods that are harmful to the people who consume them and are overconsumed when left to the free market.\n\n"
  "Demerit goods are often overconsumed for two reasons. First, consumers may lack information or underestimate the long-term damage to their own health, so the benefit they expect from consumption (marginal private benefit, MPB) is higher than the real benefit. Second, consumption usually creates a **negative consumption externality**: second-hand smoke harms people nearby, and alcohol-related accidents and illnesses impose costs on third parties and on the public health system.\n\n"
  "In the diagram, demand reflects MPB. Because of the external costs, the marginal social benefit (MSB) curve lies below MPB. Supply reflects the marginal private cost of production, which here equals the marginal social cost (MPC = MSC). The free market settles at Qm, where MPB = MPC. The socially optimal quantity is Qopt, where MSB = MSC.\n\n"
  "Since Qm is greater than Qopt, too much of the good is consumed: there is an **overallocation of resources**. For each unit between Qopt and Qm, the cost to society (MSC) is greater than the benefit to society (MSB), so society would be better off if those units were not produced. The shaded triangle between Qopt and Qm represents the **welfare loss**. The market therefore fails to achieve allocative efficiency, where MSB = MSC, which is why the consumption of demerit goods is a form of market failure."},
 {"id": "E-2.8-P1b", "paper": "P1", "kind": "p1b", "marks": 15, "minutes": 30, "minWords": 450, "diagram": True,
  "title": "Paper 1 (b): evaluate policies for common pool resources",
  "prompt": "Using real-world examples, evaluate the effectiveness of government policies in preventing the overuse of common pool resources. [15]",
  "keyTerms": ["common pool resource|common access resource|common resource", "tragedy of the commons", "sustainability|sustainable", "rivalrous|rival", "non-excludable", "legislation|regulation|quota", "tradable permits|cap and trade", "international agreement|cooperation|collective self-governance"],
  "defineTerm": "common pool resource",
  "checklist": [check("def", "I define common pool resources and the tragedy of the commons."),
                check("diag", "I include and explain a relevant diagram (e.g. a negative production externality from overuse, or a Pigouvian tax)."),
                check("ex", "I develop at least one real example (e.g. the North Aral Sea, a fishery quota, an emissions trading system)."),
                check("pol", "I explain at least two different policies."),
                check("eval", "I weigh their strengths and limits: measurement, enforcement, free riding, cost, equity, long run."),
                check("judge", "I end with a supported judgement on effectiveness.")],
  "model":
  "**Common pool resources** are rivalrous but non-excludable: fish stocks, forests, groundwater and the atmosphere. Because no one can easily be excluded, each user gains the full benefit of extra use but bears only a small share of the cost of depletion. The result is the **tragedy of the commons**: overuse that threatens **sustainability**.\n\n"
  "Overuse can be shown as a negative production externality: users' marginal private cost ignores the cost of depleting the resource for others and for future generations, so MSC lies above MPC and output Qm exceeds the optimum Qopt, with a welfare loss.\n\n"
  "**Legislation** such as fishing quotas, seasons and protected zones directly limits use. It is simple and gives certainty about the quantity taken. Its effectiveness depends on enforcement: monitoring large areas is costly, and illegal fishing can undermine quotas. It also gives users no reward for doing better than the rule.\n\n"
  "**Market-based policies** put a price on use. A carbon tax raises the private cost of burning fossil fuels; a **tradable permit** scheme caps total use and lets permits be traded, so cuts happen where they are cheapest. Kazakhstan has operated an emissions trading system for large emitters since 2013 (suspended in 2016–17), and the EU has done so since 2005. Both show the main weakness: when too many free permits were issued, permit prices stayed low and the incentive to cut emissions was weak. Setting the right cap or tax is difficult because the external cost is hard to measure.\n\n"
  "**Direct intervention and investment** can restore a damaged resource. The North Aral Sea had been destroyed by the diversion of rivers for irrigation; after Kazakhstan completed the Kok-Aral dam in 2005, within a World Bank-supported project, the water level of the northern sea rose and fishing recovered. This was effective because the problem was local and under one government's control. It was also costly, and it saved only part of the sea.\n\n"
  "For resources that cross borders, such as the atmosphere or migratory fish, **international agreements** are needed, but each country benefits from others' cuts whether or not it cuts its own, so free riding weakens them. **Collective self-governance**, where local users agree and enforce their own rules, can work well for small, local commons where users know each other, but not for global ones.\n\n"
  "On balance, government policies can be effective when the resource is local, the rules can be monitored and the cap or tax is set strictly enough, as the North Aral Sea shows. For global commons, effectiveness is limited by measurement problems and free riding, so the most effective approach combines a clear price or cap with international cooperation and credible enforcement."},
 {"id": "E-2.8-P2", "paper": "P2", "marks": 12, "marksLabel": "Paper 2 style · parts (a)–(d) · 12 marks", "minutes": 25,
  "title": "Paper 2: river pollution from a fertilizer plant",
  "data": {"hypothetical": True, "note": "Hypothetical data written for practice.",
   "texts": [{"id": "Text C", "body": "1. A fertilizer plant on the banks of a river in Region R produces 80,000 tonnes a year. Fishers downstream say that their catch has fallen by 30% since the plant expanded, and residents report polluted drinking water.\n\n2. An environmental agency estimates the **external cost** of the plant's pollution at $25 per tonne of fertilizer. The regional government is considering a tax of $25 per tonne, which it expects to reduce output to 70,000 tonnes a year."}]},
  "parts": [
   {"id": "a", "label": "(a)", "marks": 2, "kind": "p2def", "prompt": "Define the term **external cost** indicated in bold (Text C, paragraph 2).",
    "keyTerms": ["cost", "third party|third parties|others", "not paid|not reflected|outside|ignored"],
    "checklist": [check("c1", "I say it is a cost that falls on third parties (people outside the transaction)."), check("c2", "I say it is not paid by the producer/consumer, not reflected in the price.")],
    "model": "A cost of production or consumption that falls on third parties, people outside the transaction, and is not paid by the producer or consumer, so it is not reflected in the market price."},
   {"id": "b", "label": "(b)", "marks": 2, "kind": "numeric", "unit": "$ million", "prompt": "Calculate the tax revenue the government would receive per year if the tax is introduced.", "answer": 1.75,
    "working": "Revenue = $25 × 70,000 tonnes = $1,750,000 = **$1.75 million**."},
   {"id": "c", "label": "(c)", "marks": 4, "kind": "p2diag", "diagram": True, "minWords": 60,
    "prompt": "Using an appropriate diagram, explain why the fertilizer market is an example of market failure (Text C).",
    "keyTerms": ["negative production externality|negative externality|external cost", "MSC", "MPC", "overallocation|overproduction|over-produce", "welfare loss"],
    "checklist": [check("c1", "My diagram shows MSC above MPC (gap = $25), Qm = 80,000 above Qopt, and the welfare loss."),
                  check("c2", "I explain that the plant ignores the cost to fishers and residents, so output is above the optimum.")],
    "model": "The plant's pollution harms fishers and residents downstream, a negative production externality. The plant ignores this $25-per-tonne external cost, so MSC lies above MPC. The market produces 80,000 tonnes, where MPB = MPC, but the optimum is lower, where MSB = MSC. Resources are overallocated to fertilizer production, and the triangle between Qopt and Qm is the welfare loss."},
   {"id": "d", "label": "(d)", "marks": 4, "kind": "p2diag", "diagram": True, "minWords": 60,
    "prompt": "Using an appropriate diagram, explain how the proposed tax could correct the market failure.",
    "keyTerms": ["Pigouvian tax|tax", "MPC", "MSC", "internalise|internalize|internalises", "optimal|optimum|Qopt"],
    "checklist": [check("c1", "My diagram shows MPC shifting up by $25 to MPC + tax = MSC, output falling to 70,000 = Qopt."),
                  check("c2", "I explain that the tax makes the plant pay the external cost (internalises it), removing the welfare loss.")],
    "model": "A $25 tax per tonne raises the plant's marginal private cost by the full external cost, shifting MPC up to MPC + tax, which coincides with MSC. The plant now pays for the damage it causes: the externality is internalised. Output falls from 80,000 to 70,000 tonnes, where MSB = MSC, so the welfare loss is removed (if the $25 estimate is accurate)."}]},
]

save({"id": "E-2.8", "intro": "Why markets fail when production or consumption affects third parties, how common pool resources get overused, and what governments can do about it. HL adds welfare-loss calculations.",
      "misconception": {"wrong": "The optimal amount of pollution is zero, so a good policy stops all pollution.", "right": "The optimum is where MSB = MSC. Cutting pollution has costs too, so the target is Qopt, not zero output."},
      "notes": notes, "keyTerms": keyTerms, "items": items, "exam": exam})
