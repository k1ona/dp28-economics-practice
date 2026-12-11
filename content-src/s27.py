import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from common import *

# Diagram data (10 x 10 grid; D: P = 9 - 0.8Q, S: P = 1 + 0.8Q, Qe = 5, Pe = 5).
ceiling = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Figure 1. A binding maximum price (price ceiling)",
  "lines": [D, S, {"id": "pmax", "label": "Pmax", "color": "m", "pts": [[0, 3.4], [9.5, 3.4]]}],
  "points": [E0, {"x": 3, "y": 3.4, "xTick": "Qs", "guide": True}, {"x": 7, "y": 3.4, "xTick": "Qd", "guide": True}],
  "regions": [{"id": "wl", "pts": [[3, 6.6], [3, 3.4], [5, 5]], "shade": True, "fill": "b", "tag": "WL"}],
  "marks": [{"x": 5, "y": 1.6, "text": "shortage = Qd − Qs"}], "alt": "Demand and supply with a maximum price below equilibrium creating a shortage and a welfare loss triangle"}
floor = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Figure 2. A binding minimum price (price floor) with the government buying the surplus",
  "lines": [D, S, {"id": "pmin", "label": "Pmin", "color": "m", "pts": [[0, 6.6], [9.5, 6.6]]}],
  "points": [E0, {"x": 3, "y": 6.6, "xTick": "Qd"}, {"x": 7, "y": 6.6, "xTick": "Qs"}],
  "regions": [{"id": "gov", "pts": [[3, 0], [7, 0], [7, 6.6], [3, 6.6]], "shade": True, "fill": "c", "tag": "Gov. spending"}],
  "alt": "Minimum price above equilibrium creating a surplus that the government buys"}
TAXLINE = {"id": "St", "label": "S + tax", "color": "s", "dash": True, "pts": [[0, 3], [10, 11]]}
tax = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Figure 3. A specific (per-unit) indirect tax of 2",
  "lines": [D, S, TAXLINE],
  "points": [E0, {"x": 3.75, "y": 6, "xTick": "Qt", "yTick": "Pc"}, {"x": 3.75, "y": 4, "yTick": "Pp", "guide": False}],
  "regions": [
    {"id": "A", "pts": [[0, 5], [3.75, 5], [3.75, 6], [0, 6]], "tag": "A"},
    {"id": "B", "pts": [[0, 4], [3.75, 4], [3.75, 5], [0, 5]], "tag": "B"},
    {"id": "C", "pts": [[3.75, 6], [3.75, 4], [5, 5]], "tag": "C"},
    {"id": "D", "pts": [[0, 6], [3.75, 6], [0, 9]], "tag": "D"},
    {"id": "E", "pts": [[0, 1], [0, 4], [3.75, 4]], "tag": "E"}],
  "alt": "Specific tax shifts supply up by the tax; consumer price Pc, producer price Pp, areas A to E"}
tax_shaded = {**tax, "title": "Figure 3. Specific tax: A + B = tax revenue (A paid by consumers, B by producers), C = welfare loss",
  "regions": [dict(r, shade=r["id"] in ("A", "B", "C"), fill={"A": "a", "B": "c", "C": "b"}.get(r["id"], "a")) for r in tax["regions"]]}
SUBLINE = {"id": "Ss", "label": "S − subsidy", "color": "s", "dash": True, "pts": [[1.25, 0], [12, 8.6]]}
subsidy = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Figure 4. A specific subsidy of 2 per unit paid to producers",
  "lines": [D, S, SUBLINE],
  "points": [E0, {"x": 6.25, "y": 4, "xTick": "Qs", "yTick": "Pc"}, {"x": 6.25, "y": 6, "yTick": "Pp", "guide": False}],
  "regions": [
    {"id": "G", "pts": [[0, 4], [6.25, 4], [6.25, 6], [0, 6]], "tag": "G"},
    {"id": "W", "pts": [[5, 5], [6.25, 6], [6.25, 4]], "tag": "W"},
    {"id": "X", "pts": [[0, 6], [0, 9], [5, 5]], "tag": "X"}],
  "alt": "Subsidy shifts supply down by the subsidy; consumers pay Pc, producers receive Pp"}
subsidy_shaded = {**subsidy, "title": "Figure 4. Subsidy: rectangle G = government spending; triangle W = welfare loss (over-allocation)",
  "regions": [dict(r, shade=r["id"] in ("G", "W"), fill="c" if r["id"] == "G" else "b") for r in subsidy["regions"] if r["id"] != "X"]}

notes = [
 {"id": "why", "title": "Why governments intervene in markets", "body":
  "Markets allocate resources through prices, but governments step in for several reasons:\n\n"
  "- **To earn revenue**: indirect taxes on goods such as fuel, alcohol and tobacco raise money for public spending.\n"
  "- **To support firms**: for example farmers, whose incomes swing with harvests and world prices.\n"
  "- **To support low-income households**: keeping basic food, fuel or housing affordable.\n"
  "- **To influence production or consumption**: discouraging goods judged harmful and encouraging goods judged beneficial.\n"
  "- **To correct market failure**: covered in 2.8–2.12.\n"
  "- **To promote equity**: a fairer distribution of income or access.\n\n"
  "Every intervention has **consequences for different stakeholders**: consumers, producers, workers, the government budget and society. A good answer always asks *who gains, who loses, and what happens to the allocation of resources*. Intervention is never costless: it uses tax money, needs enforcement, and can create new problems."},
 {"id": "ceiling", "title": "Maximum prices (price ceilings)", "body":
  "A **maximum price** is a legal upper limit on price, set **below** the equilibrium price so that it binds. A ceiling set above equilibrium changes nothing.\n\n"
  "Reading Figure 1: at Pmax, producers supply only **Qs** (a movement down the supply curve) while consumers want **Qd** (a movement down the demand curve). The gap Qd − Qs is a **shortage** (excess demand). Neither curve shifts.",
  "diagrams": [ceiling],
  "after":
  "**Consequences**\n\n"
  "- **Non-price rationing**: queues, first come first served, favouritism, or government rationing (coupons).\n"
  "- **Parallel (black) markets**: some buyers will pay more than Pmax, so goods are resold illegally.\n"
  "- **Underallocation of resources**: only Qs is produced although consumers value units up to Qe above their cost. The lost value is the **welfare loss** (WL in Figure 1), so allocative efficiency falls.\n"
  "- **Stakeholders**: consumers who still buy pay less and gain; consumers who cannot buy lose; producers sell less at a lower price and lose; the government may face enforcement costs and pressure to subsidise producers.\n"
  "- **Long run**: supply becomes more elastic over time, so the shortage usually grows (for example, landlords leave a rent-controlled market).",
  "example": {"title": "Kazakhstan: fuel price freeze, 2025–26", "body": "The government froze the retail prices of AI-92 petrol and diesel from 16 October 2025 as an anti-inflation measure; the freeze ended on 1 April 2026 and was followed by small, managed monthly increases. Cheap domestic fuel compared with neighbouring countries creates an incentive to export fuel illegally, so export restrictions were extended. This is exactly the shortage and parallel-market logic of Figure 1.", "source": "primeminister.kz announcement (Oct 2025); Interfax (3 Apr 2026); The Times of Central Asia (2026)"}},
 {"id": "floor", "title": "Minimum prices (price floors)", "body":
  "A **minimum price** is a legal lower limit on price, set **above** the equilibrium price. Common examples: minimum prices for farm products and the **minimum wage** in the labour market.\n\n"
  "At Pmin, consumers buy only **Qd** but producers supply **Qs**: a **surplus** (excess supply) of Qs − Qd. To keep the price at Pmin, the government often buys the surplus, spending Pmin × (Qs − Qd), the rectangle in Figure 2.",
  "diagrams": [floor],
  "after":
  "**Consequences**\n\n"
  "- Producers who sell gain a higher price; consumers pay more and buy less.\n"
  "- Government spending on buying and storing the surplus has an **opportunity cost** (that money could fund schools or hospitals); surpluses may be destroyed or dumped abroad.\n"
  "- Resources are **overallocated**: more is produced than consumers want at that price, so allocative efficiency falls.\n"
  "- Inefficient producers are protected, reducing the incentive to cut costs.\n"
  "- **Minimum wage**: a wage above equilibrium raises the incomes of workers who keep their jobs but can create unemployment (a surplus of labour), especially among low-skilled workers."},
 {"id": "tax", "title": "Indirect taxes", "body":
  "An **indirect tax** is a tax on spending on goods and services, paid to the government by the producer (who passes part of it to consumers). A **specific tax** is a fixed amount per unit (e.g. 60 ₸ per litre); an **ad valorem tax** is a percentage of the price (e.g. 12% VAT).\n\n"
  "A specific tax adds to firms' costs, so the **supply curve shifts up (left) by the amount of the tax**: S → S + tax in Figure 3. The new equilibrium has a higher price paid by consumers (**Pc**), a lower price kept by producers (**Pp** = Pc − tax) and a lower quantity (**Qt**).",
  "diagrams": [tax_shaded],
  "after":
  "**Reading Figure 3**\n\n"
  "- Tax revenue = tax per unit × Qt = **A + B**.\n"
  "- **Consumer incidence (burden)** = (Pc − Pe) × Qt = **A**. **Producer incidence** = (Pe − Pp) × Qt = **B**.\n"
  "- **C** is the **welfare loss**: units between Qt and Qe that consumers valued above their cost are no longer traded.\n\n"
  "**Who pays more?** The side that is **less elastic** bears more of the tax. With inelastic demand (cigarettes, fuel), consumers carry most of it and quantity falls only a little: good for revenue, weak for reducing consumption.\n\n"
  "**Stakeholders**: consumers pay more; producers receive less and sell less, so some workers may lose jobs; the government gains revenue; society may gain if the good is harmful (see 2.8). Taxes on necessities take a larger share of poor households' income: they are **regressive**.",
  "example": {"title": "UK Soft Drinks Industry Levy (from 2018)", "body": "A two-tier levy on producers of sugary soft drinks, higher for drinks with more sugar. Evaluations find a lasting fall in the sugar bought from soft drinks without a fall in the volume of drinks, because most producers **reformulated** their drinks to fall below the threshold. A tax can change what firms produce, not only what consumers buy.", "source": "GOV.UK policy paper on the Soft Drinks Industry Levy; Rogers et al. (2023), BMJ Open"}},
 {"id": "subsidy", "title": "Subsidies", "body":
  "A **subsidy** is a payment by the government to producers per unit of output (or to lower their costs). It **shifts supply down (right) by the amount of the subsidy**: S → S − subsidy in Figure 4. Consumers pay a lower price (**Pc**), producers receive **Pp** = Pc + subsidy, and quantity rises.",
  "diagrams": [subsidy_shaded],
  "after":
  "- Government spending = subsidy per unit × new quantity = rectangle **G**.\n"
  "- Consumers gain (lower price, more consumed); producers gain (higher price received, more sold); workers in the industry may gain jobs.\n"
  "- **Costs**: the spending has an **opportunity cost**; resources are **overallocated** (triangle W is a welfare loss) unless the good brings wider benefits (2.8); subsidies are hard to remove once firms depend on them, and they can protect inefficient firms.\n"
  "- Subsidies are used to lower prices of necessities, support farmers, encourage goods with external benefits and help exporters."},
 {"id": "other", "title": "Direct provision and command and control", "body":
  "- **Direct provision**: the government supplies a good or service itself, often free at the point of use (state schools, public health care, roads). It ensures access regardless of income but must be financed by taxes.\n"
  "- **Command and control regulation**: laws that require or forbid behaviour (bans on smoking indoors, age limits, emission limits, food-safety standards). It works quickly and clearly, but needs inspection and fines to be enforced and does not give firms an incentive to do better than the limit.\n\n"
  "Compare these with **market-based** tools (taxes, subsidies), which change prices and leave the choice to buyers and sellers."},
 {"id": "nudge", "hl": True, "title": "Consumer nudges (HL)", "body":
  "A **nudge** changes the way a choice is presented (the **choice architecture**) to steer behaviour **without** banning options or changing prices much. It draws on behavioural economics (2.4).\n\n"
  "- **Default options**: automatic enrolment in pension saving or organ donation, with the right to opt out.\n"
  "- **Framing and information**: traffic-light food labels, energy bills that compare you with neighbours.\n"
  "- **Placement**: healthy food at eye level, sweets away from the checkout.\n\n"
  "Nudges are cheap and preserve choice, but effects can be small or fade, and they raise questions about who decides what is \"good\" for consumers."},
 {"id": "calc", "hl": True, "title": "HL calculations: effects on markets and stakeholders", "body":
  "HL questions give linear functions, for example **Qd = 100 − 2P** and **Qs = −20 + 4P** (Qd = quantity demanded, Qs = quantity supplied, P = price). **Hypothetical data.**\n\n"
  "1. **Equilibrium**: set Qd = Qs: 100 − 2P = −20 + 4P → 120 = 6P → **P = 20**, Q = 100 − 40 = **60**.\n"
  "2. **Specific tax of 3**: producers keep P − 3, so Qs = −20 + 4(P − 3) = −32 + 4P. Then 100 − 2P = −32 + 4P → **Pc = 22**, **Pp = 19**, **Q = 56**.\n"
  "3. **Tax revenue** = 3 × 56 = **168**; consumer incidence = (22 − 20) × 56 = 112; producer incidence = (20 − 19) × 56 = 56.\n"
  "4. **Maximum price of 15**: Qd = 100 − 30 = 70, Qs = −20 + 60 = 40, **shortage = 30**.\n"
  "5. **Subsidy of 1.5**: Qs = −20 + 4(P + 1.5) = −14 + 4P → Pc = 19, Pp = 20.5, Q = 62; **government spending** = 1.5 × 62 = **93**.\n"
  "6. **Changes in surplus**: consumer surplus = ½ × base × height of the triangle under demand and above price; compare before and after.\n\n"
  "Always state units, show working (method marks), and use the right price for each stakeholder: consumers at Pc, producers at Pp."},
]

keyTerms = [
 {"term": "Maximum price (price ceiling)", "def": "A legal upper limit on the price of a good, set below the equilibrium price."},
 {"term": "Minimum price (price floor)", "def": "A legal lower limit on the price of a good, set above the equilibrium price."},
 {"term": "Shortage (excess demand)", "def": "The amount by which quantity demanded exceeds quantity supplied at a given price."},
 {"term": "Surplus (excess supply)", "def": "The amount by which quantity supplied exceeds quantity demanded at a given price."},
 {"term": "Parallel market", "def": "An illegal market in which goods are bought and sold at prices above a legal maximum price."},
 {"term": "Indirect tax", "def": "A tax on spending on goods and services, paid to the government by producers, who can pass part of it on to consumers."},
 {"term": "Specific tax", "def": "An indirect tax of a fixed amount per unit sold."},
 {"term": "Ad valorem tax", "def": "An indirect tax charged as a percentage of the price of the good."},
 {"term": "Tax incidence", "def": "How the burden of a tax is shared between consumers and producers; the less elastic side bears more."},
 {"term": "Subsidy", "def": "A payment by the government to producers, usually per unit, that lowers their costs and shifts supply to the right."},
 {"term": "Welfare loss", "def": "The loss of social surplus when the quantity traded differs from the allocatively efficient quantity."},
 {"term": "Command and control regulation", "def": "Laws or rules that require or forbid certain behaviour, enforced by inspection and penalties."},
 {"term": "Direct provision", "def": "The government supplies a good or service itself, often free at the point of use and financed by taxes."},
 {"term": "Nudge", "def": "A change in how choices are presented that steers behaviour without banning options or significantly changing incentives.", "hl": True},
]

items = [
 mcq("E-2.7-01", "To be effective (binding), a maximum price must be set:", [
   ("Below the equilibrium price", True, "Only a ceiling below equilibrium stops the price rising to where it would settle."),
   ("Above the equilibrium price", False, "The market price is already below it, so it has no effect."),
   ("At the equilibrium price", False, "Nothing changes: the market already clears there."),
   ("Above the highest price on the demand curve", False, "That would never bind.")]),
 shift("E-2.7-02", "The government sets a maximum price for bread below the equilibrium price.", "none", None,
   "A price control does **not** shift demand or supply. At the lower price there is a movement down the supply curve (quantity supplied falls) and down the demand curve (quantity demanded rises): a shortage. Mixing up shifts and movements is the most common mistake in this topic."),
 shift("E-2.7-03", "The government introduces a specific tax on producers of cigarettes.", "S", "left",
   "A tax raises firms' costs per unit, so **supply shifts up (to the left) by the amount of the tax**. Price rises and quantity falls. Demand does not shift: consumers' willingness to pay is unchanged."),
 shift("E-2.7-04", "The government pays wheat farmers a subsidy for every tonne they produce.", "S", "right",
   "A subsidy lowers producers' costs, so **supply shifts down (to the right) by the amount of the subsidy**. Price falls and quantity rises."),
 area("E-2.7-05", "Figure 3 shows a specific tax. Click **every** area that shows the government's tax revenue.", tax, ["A", "B"],
   "Tax revenue = tax per unit (Pc − Pp) × quantity traded Qt = A + B. Area A is the part paid by consumers, B the part paid by producers."),
 area("E-2.7-06", "Click the area that shows the **share of the tax paid by consumers** (consumer incidence).", {**tax, "title": "Figure 3. A specific tax"}, ["A"],
   "Consumers now pay Pc instead of Pe, on Qt units: (Pc − Pe) × Qt = A. B is the producers' share."),
 area("E-2.7-07", "Click the area that shows the **welfare loss** caused by the tax.", tax, ["C"],
   "C is the welfare loss: between Qt and Qe, consumers valued the units above their cost of production, but these units are no longer traded."),
 mcq("E-2.7-08", "Demand for petrol is price inelastic. A specific tax on petrol will mainly:", [
   ("Be paid by consumers, with a small fall in quantity", True, "The less elastic side bears more of the tax. Consumers cannot easily switch, so price rises by most of the tax and quantity falls little."),
   ("Be paid by producers, with a large fall in quantity", False, "That happens when demand is elastic."),
   ("Be shared equally whatever the elasticities", False, "The split depends on the relative elasticities of demand and supply."),
   ("Raise little revenue", False, "Because quantity falls little, revenue is relatively large.")]),
 classify("E-2.7-09", "A maximum price is set below equilibrium for a staple food. Who gains and who loses?", [("gain", "Gains"), ("lose", "Loses")], [
   ("Consumers who still manage to buy the good", "gain", "They pay a lower price."),
   ("Consumers who cannot find the good in the shops", "lose", "The shortage means some demand is not met."),
   ("Producers of the good", "lose", "They sell less at a lower price, so revenue falls."),
   ("People selling the good illegally above the maximum price", "gain", "The shortage creates a parallel market."),
   ("Society as a whole (allocative efficiency)", "lose", "Fewer units are produced than the efficient quantity: a welfare loss.")]),
 multi("E-2.7-10", "Which are reasons for governments to intervene in markets? Choose all that apply.", [
   ("To earn government revenue", True, "Indirect taxes raise revenue."),
   ("To support low-income households", True, "For example, keeping basic food affordable."),
   ("To correct market failure", True, "Externalities, public goods and so on (2.8–2.12)."),
   ("To guarantee that every market reaches equilibrium faster", False, "Free markets move towards equilibrium on their own; intervention usually moves them away from it."),
   ("To support firms such as farmers", True, "Price floors and subsidies protect producers' incomes.")]),
 mcq("E-2.7-11", "A minimum price for wheat is set above equilibrium, and the government buys the surplus. Government spending equals:", [
   ("Pmin × (Qs − Qd)", True, "The government buys the surplus, Qs − Qd, at the minimum price."),
   ("Pmin × Qd", False, "That is what consumers spend."),
   ("Pe × (Qs − Qd)", False, "The government must pay the minimum price, not the old equilibrium price."),
   ("(Pmin − Pe) × Qs", False, "That is not the cost of buying the surplus.")]),
 match("E-2.7-12", "Match each policy to its main drawback.", [
   ("Maximum price", "Shortages and parallel markets"),
   ("Minimum price with government purchase", "Costly surpluses to store or dispose of"),
   ("Indirect tax on a necessity", "Takes a larger share of poor households' income"),
   ("Subsidy", "Opportunity cost of government spending"),
   ("Command and control regulation", "Needs costly monitoring and enforcement")]),
 mcq("E-2.7-13", "Which is an example of a consumer nudge?", [
   ("Making a healthy meal the default option in a school canteen", True, "The choice set is unchanged; only the presentation (default) changes."),
   ("Banning the sale of energy drinks to under-16s", False, "That is command and control regulation."),
   ("A 20% tax on sugary drinks", False, "That changes the price: a market-based policy."),
   ("Paying a subsidy to fruit growers", False, "That changes costs and prices.")], hl=True),
 numeric("E-2.7-14", "A specific tax of ${t} per unit is placed on a good. After the tax, {q} thousand units are sold per week. Calculate the government's weekly tax revenue (in $ thousand).",
   {"t": [1, 6, 0.5], "q": [20, 90, 5]}, answer="t*q", unit="$ thousand",
   solution="Tax revenue = tax per unit × quantity sold after the tax = {t} × {q} = **{=t*q}** ($ thousand)."),
 numeric("E-2.7-15", "Before a tax, a good sold for ${p0} and {q0} thousand units were sold. After a specific tax of ${t}, consumers pay ${p1} and {q1} thousand units are sold.",
   {"p0": [10, 20, 1], "t": [2, 4, 1], "share": [0.25, 0.75, 0.25], "q0": [60, 100, 10], "fall": [5, 20, 5]},
   derive={"p1": "p0 + t*share", "q1": "q0 - fall", "pp": "p0 + t*share - t"},
   parts=[{"label": "Price producers keep ($)", "answer": "p1 - t"},
          {"label": "Consumer share of the tax revenue ($ thousand)", "answer": "(p1 - p0)*q1"},
          {"label": "Producer share of the tax revenue ($ thousand)", "answer": "(p0 - (p1 - t))*q1"}],
   solution="Producers keep Pc − tax = {p1} − {t} = **{=p1-t}**. Consumer share = (Pc − Pe) × Q = ({p1} − {p0}) × {q1} = **{=(p1-p0)*q1}**. Producer share = (Pe − Pp) × Q = ({p0} − {=p1-t}) × {q1} = **{=(p0-(p1-t))*q1}**. The two shares add up to the tax revenue {t} × {q1} = {=t*q1}."),
 numeric("E-2.7-16", "The market for a good is given by **Qd = {a} − {b}P** and **Qs = {c} + {d}P** (P in $, Q in units per day). The government imposes a specific tax of ${t} per unit. *Hint: after the tax, Qs = {c} + {d}(P − {t}).*",
   {"a": [80, 140, 10], "b": [2, 4, 1], "c": [-20, 0, 10], "d": [2, 5, 1], "t": [1, 5, 1]},
   derive={"pc": "(a - c + d*t)/(b + d)", "q": "a - b*(a - c + d*t)/(b + d)"},
   require=["q > 5", "(a - c)/(b + d) - t*b/(b+d) > 0.5"],
   parts=[{"label": "Price paid by consumers, Pc ($)", "answer": "pc"},
          {"label": "Quantity traded after the tax", "answer": "q"},
          {"label": "Government tax revenue ($)", "answer": "t*q"}],
   solution="Set Qd = Qs with the tax: {a} − {b}P = {c} + {d}(P − {t}). So {=a-c+d*t} = {=b+d}P, giving **Pc = {=pc}**. Quantity = {a} − {b} × {=pc} = **{=q}**. Producers keep Pc − {t} = {=pc-t}. Tax revenue = {t} × {=q} = **{=t*q}**.", hl=True),
 numeric("E-2.7-17", "The market for a good is given by **Qd = {a} − {b}P** and **Qs = {c} + {d}P**. The government sets a maximum price of ${pm}.",
   {"a": [100, 160, 10], "b": [2, 4, 1], "c": [-20, 10, 10], "d": [2, 4, 1], "cut": [2, 5, 1]},
   derive={"pe": "(a - c)/(b + d)", "pm": "round((a - c)/(b + d) - cut, 0)"},
   require=["c + d*round((a - c)/(b + d) - cut, 0) > 0"],
   parts=[{"label": "Quantity demanded at the maximum price", "answer": "a - b*pm"},
          {"label": "Quantity supplied at the maximum price", "answer": "c + d*pm"},
          {"label": "Size of the shortage", "answer": "(a - b*pm) - (c + d*pm)"}],
   solution="The equilibrium price is ({a} − ({c})) ÷ ({b} + {d}) = {=pe}, so the ceiling of {pm} binds. Qd = {a} − {b} × {pm} = **{=a-b*pm}**. Qs = {c} + {d} × {pm} = **{=c+d*pm}**. Shortage = Qd − Qs = **{=(a-b*pm)-(c+d*pm)}**.", hl=True),
 numeric("E-2.7-18", "The market for a good is given by **Qd = {a} − {b}P** and **Qs = {c} + {d}P**. The government pays producers a subsidy of ${s} per unit. *Hint: with the subsidy, Qs = {c} + {d}(P + {s}).*",
   {"a": [80, 140, 10], "b": [2, 4, 1], "c": [-20, 0, 10], "d": [2, 5, 1], "s": [1, 4, 1]},
   derive={"pc": "(a - c - d*s)/(b + d)", "q": "a - b*(a - c - d*s)/(b + d)"},
   require=["(a - c - d*s)/(b + d) > 1"],
   parts=[{"label": "Price paid by consumers, Pc ($)", "answer": "pc"},
          {"label": "Quantity traded with the subsidy", "answer": "q"},
          {"label": "Total government spending on the subsidy ($)", "answer": "s*q"}],
   solution="{a} − {b}P = {c} + {d}(P + {s}) → {=a-c-d*s} = {=b+d}P → **Pc = {=pc}**. Quantity = {a} − {b} × {=pc} = **{=q}**. Producers receive Pc + {s} = {=pc+s}. Spending = {s} × {=q} = **{=s*q}**.", hl=True),
]

exam = [
 {"id": "E-2.7-P1a", "paper": "P1", "kind": "p1a", "marks": 10, "minutes": 20, "minWords": 250, "diagram": True,
  "title": "Paper 1 (a): maximum prices and resource allocation",
  "prompt": "Explain how a maximum price set below the equilibrium price can lead to a misallocation of resources. [10]",
  "keyTerms": ["maximum price|price ceiling", "equilibrium", "shortage|excess demand", "quantity supplied", "quantity demanded", "allocative efficiency|allocatively efficient|misallocation", "welfare loss|deadweight loss", "parallel market|black market"],
  "defineTerm": "maximum price",
  "checklist": [
    check("def", "I define a maximum price (a legal upper limit set below equilibrium)."),
    check("diag", "My diagram shows Pmax below Pe, Qs and Qd read from the curves, the shortage, and the welfare loss triangle."),
    check("move", "I explain movements along both curves (quantity supplied falls, quantity demanded rises), not shifts."),
    check("short", "I explain the shortage and at least one consequence: queues, non-price rationing or a parallel market."),
    check("ae", "I explain why this is a misallocation: underallocation, units with MB > MC no longer produced, welfare loss.")],
  "model":
  "A **maximum price** is a legal upper limit on the price of a good, set by the government below the market equilibrium price so that it is binding.\n\n"
  "In the diagram, the free market settles at Pe and Qe, where demand equals supply. At this point the price signals both how much consumers value the last unit and how much it costs to produce, so resources are allocated efficiently: marginal benefit equals marginal cost.\n\n"
  "When the government sets a maximum price, Pmax, below Pe, producers respond to the lower price by reducing the quantity they supply. This is a movement down the supply curve to Qs: at a lower price, fewer units are profitable to produce. At the same time, the lower price makes the good more affordable, so the quantity demanded rises, a movement down the demand curve to Qd. Neither curve shifts. Because Qd is greater than Qs, there is a **shortage** (excess demand) equal to Qd − Qs.\n\n"
  "In a free market the shortage would push the price back up, but the law prevents this, so the price mechanism can no longer ration the good. The good is allocated by non-price methods instead, such as queues, first come first served, or favouritism, which do not ensure that the good goes to those who value it most. Some consumers will be willing to pay more than Pmax, which creates a parallel market where the good is resold illegally at higher prices.\n\n"
  "Most importantly, only Qs is produced. For every unit between Qs and Qe, consumers' marginal benefit (shown by the demand curve) is greater than the marginal cost of producing it (shown by the supply curve), yet these units are not produced. Too few resources are allocated to this good: an **underallocation of resources**. The value lost is the **welfare loss** triangle between Qs and Qe in the diagram. Allocative efficiency is therefore lost, which is why a maximum price misallocates resources, even if it helps the consumers who are able to buy at the lower price."},
 {"id": "E-2.7-P1b", "paper": "P1", "kind": "p1b", "marks": 15, "minutes": 30, "minWords": 450, "diagram": True,
  "title": "Paper 1 (b): evaluate price controls",
  "prompt": "Using real-world examples, evaluate the effectiveness of price controls in protecting the living standards of low-income households. [15]",
  "keyTerms": ["maximum price|price ceiling", "minimum price|price floor|minimum wage", "shortage|excess demand", "surplus|excess supply|unemployment", "parallel market|black market", "equity|equitable|fair", "price elasticity|elastic|inelastic", "stakeholders|consumers|producers"],
  "defineTerm": "price control",
  "checklist": [
    check("def", "I define price controls (maximum and/or minimum prices)."),
    check("diag", "I include at least one correctly labelled price-control diagram and explain it."),
    check("ex", "I use at least one real-world example with details (country, product, dates) and link it to the theory."),
    check("pro", "I explain how the control can help low-income households (lower prices, higher wages)."),
    check("con", "I explain the costs: shortages, parallel markets, unemployment, lower quality, enforcement, long-run supply response."),
    check("eval", "I weigh the arguments using short run vs long run, elasticity, and who gains and who loses."),
    check("alt", "I compare with an alternative (targeted transfers, vouchers, subsidies)."),
    check("judge", "I end with a supported judgement that answers 'how effective'.")],
  "model":
  "Price controls are legal limits on prices set by the government. A **maximum price** is set below equilibrium to keep a good affordable; a **minimum price** is set above equilibrium, for example a minimum wage to raise the pay of low-wage workers.\n\n"
  "A maximum price on a necessity such as fuel or bread can protect low-income households in the short run. In the diagram, Pmax below Pe lowers the price paid by those who buy the good. Because necessities take a large share of poor households' budgets, this raises their real income and improves **equity**. Kazakhstan used this logic when it froze the retail prices of AI-92 petrol and diesel from 16 October 2025 as an anti-inflation measure, protecting households from fuel price rises at a time of high inflation.\n\n"
  "However, at Pmax quantity supplied falls to Qs while quantity demanded rises to Qd, creating a shortage. The households the policy is meant to help may not be able to buy the good at all, or may spend time queuing. The shortage also creates incentives for parallel markets. In Kazakhstan, domestic fuel became cheap compared with neighbouring countries, which encouraged illegal exports, and export restrictions had to be extended: the price control needed further intervention to work. The freeze ended on 1 April 2026 and was followed by managed monthly increases, so it delayed rather than removed the price rise.\n\n"
  "The effectiveness depends on **price elasticity of supply**. In the short run supply may be inelastic, so the shortage is small; in the long run producers can leave the market or cut investment, so supply becomes more elastic and the shortage grows. Price controls are therefore more effective as a temporary measure than as a permanent one.\n\n"
  "Price controls are also poorly targeted. A maximum price lowers the price for every buyer, so richer households, who often consume more fuel, gain more in absolute terms than poor ones. A **targeted transfer or voucher** for low-income households would protect them without creating a shortage, because the market price still signals scarcity to producers. Kazakhstan's stated plan to move from direct price regulation of socially significant foods towards targeted digital food vouchers reflects this trade-off.\n\n"
  "Minimum wages show the same tension. A wage above equilibrium raises the income of low-paid workers who keep their jobs, but where labour demand is elastic it can reduce employment for the least skilled, harming some of the people it aims to help.\n\n"
  "On balance, price controls can protect low-income households only in the short run and only where shortages are small. Because they cause shortages, parallel markets and long-run falls in supply, and because they help rich and poor alike, targeted income support is usually a more effective and more equitable way to protect living standards."},
 {"id": "E-2.7-P2", "paper": "P2", "marks": 31, "marksLabel": "Paper 2 style · parts (a)–(e) and (g) · 31 marks", "minutes": 75,
  "title": "Paper 2: a tax on sugary drinks in Country Q",
  "instructions": "Read the text and data, then answer every part. Calculation parts are checked straight away; written parts get feedback.",
  "data": {"hypothetical": True, "note": "Hypothetical data written for practice.",
   "texts": [{"id": "Text A", "body":
    "1. Country Q has one of the fastest-rising rates of obesity in its region. In January, the government introduced an **indirect tax** of $0.50 per litre on sugary soft drinks, paid by producers.\n\n"
    "2. In the first year, the average price of sugary drinks rose from $2.00 to $2.40 per litre, and sales fell from 500 million litres to 450 million litres. The government will use the tax revenue to fund sports facilities in schools.\n\n"
    "3. At the same time, the government began paying a **subsidy** to producers of bottled water, so that water would become a cheaper substitute.\n\n"
    "4. Critics argue that the tax is regressive, because low-income households spend a larger share of their income on soft drinks. Some producers have announced that they will reduce the sugar content of their drinks so that they fall outside the tax."}]},
  "parts": [
   {"id": "ai", "label": "(a) (i)", "marks": 2, "kind": "p2def", "prompt": "Define the term **indirect tax** indicated in bold (Text A, paragraph 1).",
    "keyTerms": ["tax|taxes", "spending|expenditure|goods and services", "producers|firms|sellers", "government"],
    "checklist": [check("c1", "I say it is a tax on spending on goods and services."), check("c2", "I say it is paid to the government by producers/sellers, who may pass part of it on to consumers.")],
    "model": "A tax on spending on goods and services, collected from producers (sellers), who may pass part of it on to consumers through a higher price."},
   {"id": "aii", "label": "(a) (ii)", "marks": 2, "kind": "p2def", "prompt": "Define the term **subsidy** indicated in bold (Text A, paragraph 3).",
    "keyTerms": ["payment|paid|money", "government", "producers|firms", "costs|price|supply|output"],
    "checklist": [check("c1", "I say it is a payment from the government to producers (firms)."), check("c2", "I say it lowers costs / is per unit of output / increases supply.")],
    "model": "A payment by the government to producers, usually per unit of output, which lowers their costs of production and increases supply."},
   {"id": "b", "label": "(b)", "marks": 2, "kind": "numeric", "prompt": "Using information from Text A, paragraph 2, calculate the price elasticity of demand (PED) for sugary drinks.",
    "answer": -0.5, "acceptAbs": True, "tol": 0.011,
    "working": "%ΔQd = (450 − 500) ÷ 500 × 100 = −10%. %ΔP = (2.40 − 2.00) ÷ 2.00 × 100 = +20%. PED = −10 ÷ 20 = **−0.5** (inelastic). The minus sign is usually included; an answer of 0.5 is often accepted."},
   {"id": "c", "label": "(c)", "marks": 2, "kind": "numeric", "unit": "$ million", "prompt": "Calculate the government's tax revenue from the tax on sugary drinks in the first year.",
    "answer": 225, "working": "Tax revenue = tax per litre × litres sold after the tax = 0.50 × 450 million = **$225 million**."},
   {"id": "d", "label": "(d)", "marks": 4, "kind": "p2diag", "diagram": True, "minWords": 70,
    "prompt": "Using an appropriate diagram and information from Text A, explain why consumers have paid most of the tax.",
    "keyTerms": ["supply|S + tax", "price elasticity of demand|PED|inelastic", "incidence|burden|share", "consumers", "producers"],
    "checklist": [check("c1", "My diagram shows S shifting up by $0.50 to S + tax, with Pc = $2.40, Pp = $1.90 and Q falling from 500 to 450."),
                  check("c2", "I explain that demand is price inelastic (PED −0.5), so most of the tax is passed on: price rose by $0.40 of the $0.50 (80%).")],
    "model": "The tax shifts supply up by $0.50 from S to S + tax. Price rises from $2.00 to $2.40 (Pc) and quantity falls from 500 to 450 million litres, so producers keep $2.40 − $0.50 = $1.90 (Pp). Consumers pay $0.40 of the $0.50, or 80% of the tax, because demand is price inelastic (PED = −0.5): sugary drinks have few close substitutes and are habit-forming, so consumers keep buying even as the price rises. The less elastic side of the market bears more of the tax."},
   {"id": "e", "label": "(e)", "marks": 4, "kind": "p2diag", "diagram": True, "minWords": 60,
    "prompt": "Using a demand and supply diagram, explain the effect of the subsidy on the market for bottled water (Text A, paragraph 3).",
    "keyTerms": ["supply|S − subsidy", "price", "quantity", "costs", "subsidy"],
    "checklist": [check("c1", "My diagram shows supply shifting down/right (S → S − subsidy), price falling and quantity rising."),
                  check("c2", "I explain that the subsidy lowers producers' costs, so they supply more at every price, and water becomes a cheaper substitute.")],
    "model": "The subsidy lowers bottled-water producers' costs of production, so they are willing to supply more at every price: supply shifts down by the amount of the subsidy, from S to S − subsidy. The price consumers pay falls from P1 to P2 and the quantity bought rises from Q1 to Q2. Cheaper water is a closer substitute for sugary drinks, which supports the aim of the tax."},
   {"id": "g", "label": "(g)", "marks": 15, "kind": "p2eval", "diagram": True, "minWords": 450, "minutes": 30,
    "prompt": "Using information from the text/data and your knowledge of economics, evaluate the government of Country Q's decision to tax sugary drinks.",
    "keyTerms": ["indirect tax|specific tax|tax", "price elasticity of demand|PED|inelastic", "demerit good|negative externality|externality", "tax revenue|revenue", "regressive|equity", "incidence|burden", "subsidy", "stakeholders|consumers|producers"],
    "checklist": [check("diag", "I use a tax diagram with the data ($2.00 → $2.40; 500 → 450 million litres) and explain it."),
                  check("data", "I use at least three facts from the text: PED −0.5, revenue $225 million, regressive concern, reformulation, water subsidy."),
                  check("pro", "I explain the benefits: lower consumption, revenue for school sport, reformulation, cheaper substitute."),
                  check("con", "I explain the limits: inelastic demand means a small fall in quantity; regressive; jobs in the industry."),
                  check("eval", "I weigh short run vs long run, different stakeholders, and an alternative or complementary policy."),
                  check("judge", "I end with a supported judgement.")],
    "model":
    "An indirect tax on sugary drinks raises producers' costs, shifting supply up by $0.50 per litre. In Country Q the price rose from $2.00 to $2.40 and sales fell from 500 to 450 million litres, a 10% fall.\n\n"
    "The main aim is to reduce consumption, because sugary drinks can be treated as a demerit good whose consumption leads to obesity and costs for the health system that consumers do not take into account. The tax works in the right direction, but with a PED of −0.5 demand is inelastic, so a 20% rise in price cut consumption by only 10%. The health effect may therefore be modest in the short run.\n\n"
    "Inelastic demand, however, makes the tax effective at raising revenue: $225 million in the first year (0.50 × 450 million). Spending it on school sports facilities targets the same problem from another side, so the policy as a whole may achieve more than the price change alone.\n\n"
    "There may also be a supply-side response. Producers say they will reduce sugar to fall outside the tax. This would cut sugar consumption without consumers having to buy fewer drinks, and is arguably the most effective channel; it also shows that the revenue may fall over time as reformulation spreads.\n\n"
    "The subsidy on bottled water makes a close substitute cheaper. Over time, a cheaper substitute makes demand for sugary drinks more price elastic, so the same tax would lead to a larger fall in quantity in the long run than in the first year.\n\n"
    "The main drawback is equity. Text A notes that low-income households spend a larger share of their income on soft drinks, so the tax is **regressive**: they lose a larger share of their income. Yet the health benefits may also be greatest for these households, and the revenue funds facilities used by all children. Producers and workers in the industry lose sales, although reformulation limits this.\n\n"
    "Alternatives such as education campaigns or labelling avoid the regressive burden but act slowly and are easy to ignore.\n\n"
    "On balance, the tax is a sensible decision. Its direct effect on consumption is small because demand is inelastic, but combined with reformulation, the water subsidy and the use of the revenue, it is likely to reduce sugar intake over time. Its success depends on whether the revenue and the substitute reach the low-income households who carry most of the burden."}
  ]},
 {"id": "E-2.7-P3", "paper": "P3", "hl": True, "marks": 25, "marksLabel": "Paper 3 style · HL · 25 marks", "minutes": 56,
  "title": "Paper 3 (HL): keeping flour affordable in Country Z",
  "instructions": "Use the data to answer the calculation parts (show your working), then the explanation part, then write the policy recommendation.",
  "data": {"hypothetical": True, "note": "Hypothetical data written for practice. P = price in $ per bag; Q = thousands of bags per week.",
   "texts": [{"id": "Text B", "body": "After a drought, the price of flour in Country Z has risen sharply, and the government wants to keep it affordable for low-income families. The market for flour is described by the functions in Table 1. The ministry is considering two options: a maximum price of $9 per bag, or a subsidy to flour mills large enough to bring the market price down to $9."}],
   "tables": [{"title": "Table 1. The market for flour in Country Z", "head": ["Function", "Equation"], "rows": [["Demand", "Qd = 400 − 20P"], ["Supply", "Qs = −50 + 25P"]]}]},
  "parts": [
   {"id": "a1", "label": "(a) (i)", "marks": 2, "kind": "numeric", "unit": "$", "prompt": "Calculate the equilibrium price of flour.", "answer": 10,
    "working": "400 − 20P = −50 + 25P → 450 = 45P → **P = $10**."},
   {"id": "a2", "label": "(a) (ii)", "marks": 1, "kind": "numeric", "unit": "thousand bags", "prompt": "Calculate the equilibrium quantity.", "answer": 200,
    "working": "Q = 400 − 20 × 10 = **200** thousand bags per week."},
   {"id": "a3", "label": "(a) (iii)", "marks": 2, "kind": "numeric", "unit": "thousand bags", "prompt": "Calculate the shortage that a maximum price of $9 would create.", "answer": 45,
    "working": "Qd = 400 − 180 = 220; Qs = −50 + 225 = 175; shortage = 220 − 175 = **45** thousand bags."},
   {"id": "a4", "label": "(a) (iv)", "marks": 2, "kind": "numeric", "unit": "$ thousand", "prompt": "Calculate the welfare loss caused by the maximum price of $9. *Hint: find the price consumers would pay for the 175th thousand bag on the demand curve.*", "answer": 28.125, "tol": 0.02,
    "working": "At Q = 175, demand price = (400 − 175) ÷ 20 = $11.25. Welfare loss = ½ × (200 − 175) × (11.25 − 9) = ½ × 25 × 2.25 = **$28.125 thousand** (about $28,100 per week)."},
   {"id": "a5", "label": "(a) (v)", "marks": 2, "kind": "numeric", "unit": "$", "prompt": "Calculate the subsidy per bag needed for the market price to fall to $9. *Hint: at P = $9, consumers buy 220; find the price producers need to supply 220.*", "answer": 1.8,
    "working": "At P = 9, Qd = 220. Producers supply 220 when −50 + 25P = 220 → P = $10.80. Subsidy = 10.80 − 9 = **$1.80** per bag."},
   {"id": "a6", "label": "(a) (vi)", "marks": 2, "kind": "numeric", "unit": "$ thousand", "prompt": "Calculate the weekly cost of this subsidy to the government.", "answer": 396,
    "working": "Cost = $1.80 × 220 thousand bags = **$396 thousand** per week."},
   {"id": "a7", "label": "(a) (vii)", "marks": 4, "kind": "p34", "minWords": 70, "minutes": 6,
    "prompt": "Using at least two items of information from your answers above, explain why a maximum price of $9 might harm some of the low-income families it is meant to help.",
    "dataItems": ["45", "175", "220", "28"],
    "keyTerms": ["shortage|excess demand", "quantity supplied|supply", "quantity demanded|demand", "parallel market|black market|queue|rationing", "low-income"],
    "checklist": [check("items", "I use two items from my calculations, e.g. quantity supplied falls to 175 thousand while 220 thousand are demanded, a shortage of 45 thousand."),
                  check("chain", "I explain the chain: price held below equilibrium → less supplied, more demanded → shortage → rationing by queues or parallel markets."),
                  check("who", "I explain why low-income families in particular may lose (cannot queue, pay parallel-market prices, lose to better-connected buyers).")],
    "model": "At $9, below the equilibrium of $10, mills supply only 175 thousand bags a week while families want 220 thousand, a shortage of 45 thousand bags. Because price can no longer ration flour, it is rationed by queues, by sellers' favour or on a parallel market at prices above $9. Low-income families, who cannot spend hours queuing or pay parallel-market prices, are among those most likely to go without, so some of them end up worse off than at the free-market price of $10."},
   {"id": "b", "label": "(b)", "marks": 10, "kind": "p3rec", "minWords": 350, "minutes": 20,
    "prompt": "Using the data and your knowledge of economics, recommend a policy the government of Country Z could use to keep flour affordable for low-income families.",
    "keyTerms": ["maximum price|price ceiling", "subsidy", "shortage", "welfare loss", "opportunity cost", "equity|low-income", "price elasticity|inelastic|elastic", "stakeholders|consumers|producers"],
    "checklist": [check("rec", "I name one clear policy (or combination) in the first sentence."),
                  check("theory", "I explain how it works with economic theory (shifts, prices, quantities)."),
                  check("data", "I use my calculations: shortage of 45, welfare loss of about $28,000, subsidy cost of $396,000 a week."),
                  check("eval", "I weigh costs and risks: opportunity cost, targeting, enforcement, long run."),
                  check("alt", "I compare it with the other option (and/or a targeted transfer)."),
                  check("judge", "I end with a justified recommendation.")],
    "model":
    "I recommend a **temporary, targeted subsidy** rather than a maximum price, ideally paid as a flour voucher to low-income families or, if that is not possible, as a $1.80-per-bag subsidy to mills.\n\n"
    "A maximum price of $9 would lower the price, but quantity supplied would fall to 175 thousand bags while quantity demanded would rise to 220 thousand, a shortage of 45 thousand bags a week. Low-income families may be the ones who cannot find flour, or who must queue or pay a parallel-market price. The control also causes a welfare loss of about $28,000 a week, because bags that consumers value above their cost are no longer produced.\n\n"
    "A subsidy of $1.80 per bag shifts supply down so the market clears at $9 with 220 thousand bags sold: consumers pay less and there is no shortage, and mills receive $10.80, so they have an incentive to produce more after the drought. The cost is $396,000 a week, which has an opportunity cost: the money could fund schools or hospitals. A general subsidy is also poorly targeted, because it lowers the price for rich and poor households alike.\n\n"
    "A voucher given only to low-income families would reach the people the government wants to help at a lower total cost, and would leave the market price free to signal scarcity. However, it needs a reliable register of eligible households and has administrative costs.\n\n"
    "Because the drought is a temporary supply shock, the policy should be time-limited: as supply recovers, the market price will fall and the subsidy can be removed before firms come to depend on it.\n\n"
    "On balance, a temporary subsidy, targeted where possible, protects low-income families without the shortages and parallel markets that a maximum price would create, at a cost the government can control."}]},
]

sec = {"id": "E-2.7", "intro": "Why and how governments intervene in markets: price controls, indirect taxes, subsidies, direct provision and regulation, with their consequences for markets and stakeholders. HL adds consumer nudges and calculations.",
       "misconception": {"wrong": "A maximum price or a minimum price shifts the demand or supply curve.", "right": "Price controls cause movements along both curves. Only things that change costs (taxes, subsidies) or tastes and incomes shift a curve."},
       "notes": notes, "keyTerms": keyTerms, "items": items, "exam": exam}
save(sec)
