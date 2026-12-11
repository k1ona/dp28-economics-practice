import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

def L(id, label, color, p1, p2, dash=False):
    d = {"id": id, "label": label, "color": color, "pts": [p1, p2]}
    if dash: d["dash"] = True
    return d
AX = {"w": 10, "h": 10, "xLabel": "Quantity demanded", "yLabel": "Price"}

dem_move = {**AX, "title": "A movement along the demand curve: a change in the good's own price",
  "lines": [L("D", "D", "d", [0, 9], [11.25, 0])], "points": [{"x": 3, "y": 6.6, "xTick": "Q1", "yTick": "P1", "label": "A"}, {"x": 7, "y": 3.4, "xTick": "Q2", "yTick": "P2", "label": "B"}]}
dem_shift = {**AX, "title": "A shift of the demand curve: a change in a non-price determinant",
  "lines": [L("D", "D1", "d", [0, 7], [8.75, 0]), L("D2", "D2", "d", [0, 9], [11.25, 0], True)],
  "points": [{"x": 3, "y": 4.6, "xTick": "Q1", "yTick": "P1"}, {"x": 5.5, "y": 4.6, "xTick": "Q2"}], "marks": [{"x": 6.2, "y": 6.2, "text": "→ increase in demand"}]}
sup_shift = {"w": 10, "h": 10, "xLabel": "Quantity supplied", "yLabel": "Price", "title": "A shift of the supply curve: a change in a non-price determinant",
  "lines": [L("S1", "S1", "s", [0, 1], [11.25, 10]), L("S2", "S2", "s", [1.25, 0], [12, 8.6], True)],
  "points": [{"x": 5, "y": 5, "xTick": "Q1", "yTick": "P1"}, {"x": 7.5, "y": 5, "xTick": "Q2"}], "marks": [{"x": 7.4, "y": 3.0, "text": "→ increase in supply"}]}
eq = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Equilibrium, excess demand and excess supply",
  "lines": [L("D", "D", "d", [0, 9], [11.25, 0]), L("S", "S", "s", [0, 1], [12, 10.6]),
            L("ph", "", "m", [0, 7], [9.5, 7], True), L("pl", "", "m", [0, 3], [9.5, 3], True)],
  "points": [{"x": 5, "y": 5, "xTick": "Qe", "yTick": "Pe"}],
  "ticks": {"y": [{"v": 7, "label": "P high"}, {"v": 3, "label": "P low"}]},
  "marks": [{"x": 5, "y": 7.35, "text": "excess supply"}, {"x": 5, "y": 2.4, "text": "excess demand"}]}
surplus = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Consumer surplus (CS) and producer surplus (PS) at equilibrium",
  "lines": [L("D", "D = MB", "d", [0, 9], [11.25, 0]), L("S", "S = MC", "s", [0, 1], [12, 10.6])],
  "points": [{"x": 5, "y": 5, "xTick": "Qe", "yTick": "Pe"}],
  "regions": [{"id": "CS", "pts": [[0, 9], [0, 5], [5, 5]], "shade": True, "fill": "c", "tag": "CS"},
              {"id": "PS", "pts": [[0, 5], [0, 1], [5, 5]], "shade": True, "fill": "a", "tag": "PS"}]}
cs_click = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "A market in equilibrium",
  "lines": [L("D", "D", "d", [0, 9], [11.25, 0]), L("S", "S", "s", [0, 1], [12, 10.6])], "points": [{"x": 5, "y": 5, "xTick": "Qe", "yTick": "Pe"}],
  "regions": [{"id": "A", "pts": [[0, 9], [0, 5], [5, 5]], "tag": "A"}, {"id": "B", "pts": [[0, 5], [0, 1], [5, 5]], "tag": "B"},
              {"id": "C", "pts": [[5, 5], [8, 2.6], [8, 7.4]], "tag": "C"}]}

# ---------------- 2.1 Demand
n21 = [
 {"id": "law", "title": "The law of demand", "body":
  "**Demand** is the quantity of a good that consumers are **willing and able** to buy at different prices, over a period of time, ceteris paribus (all other things equal).\n\n"
  "The **law of demand**: as the price of a good falls, the quantity demanded rises, and as the price rises, the quantity demanded falls, ceteris paribus. So the demand curve slopes **downward**.\n\n"
  "**Market demand** is the sum of all the individual demands at each price (add quantities horizontally)."},
 {"id": "move", "title": "Movements along vs shifts of the demand curve", "body":
  "This is the most tested idea in the unit.\n\n"
  "- A change in the **good's own price** causes a **movement along** the demand curve: a change in **quantity demanded** (A → B).\n"
  "- A change in **any other factor** causes a **shift** of the whole curve: a change in **demand**.",
  "diagrams": [dem_move, dem_shift]},
 {"id": "det", "title": "Non-price determinants of demand", "body":
  "These shift the demand curve:\n\n"
  "- **Income**: for a **normal good**, higher income → demand rises (shift right); for an **inferior good** (cheap instant noodles, bus travel in some places), higher income → demand falls.\n"
  "- **Prices of related goods**: **substitutes** (tea and coffee): if the price of coffee rises, demand for tea rises. **Complements** (cars and petrol): if the price of cars falls, demand for petrol rises.\n"
  "- **Tastes and preferences** (fashion, advertising, health information).\n"
  "- **Future price expectations**: if consumers expect prices to rise, demand rises now.\n"
  "- **Number of consumers** (population, tourism)."},
 {"id": "hl", "hl": True, "title": "HL: why the demand curve slopes down", "body":
  "- **Income effect**: when the price falls, consumers' **real income** (purchasing power) rises, so they can buy more.\n"
  "- **Substitution effect**: when the price falls, the good becomes cheaper **relative to substitutes**, so consumers switch towards it.\n"
  "- **Law of diminishing marginal utility**: each extra unit consumed gives less additional satisfaction (marginal utility) than the one before, so consumers will buy more only if the price falls."},
]
t21 = [
 {"term": "Demand", "def": "The quantity of a good consumers are willing and able to buy at different prices over a period of time, ceteris paribus."},
 {"term": "Law of demand", "def": "Quantity demanded varies inversely with price, ceteris paribus."},
 {"term": "Ceteris paribus", "def": "All other things being equal: only the factor being studied changes."},
 {"term": "Normal good", "def": "A good whose demand rises when income rises."},
 {"term": "Inferior good", "def": "A good whose demand falls when income rises."},
 {"term": "Substitutes", "def": "Goods that can be used in place of each other; a rise in the price of one raises demand for the other."},
 {"term": "Complements", "def": "Goods used together; a rise in the price of one lowers demand for the other."},
 {"term": "Marginal utility", "def": "The extra satisfaction from consuming one more unit of a good.", "hl": True},
]
i21 = [
 shift("E-2.1-01", "The price of mobile phones falls. Think about the market for mobile phones.", "none", None,
   "A change in the good's **own price** causes a movement along the demand curve (quantity demanded rises), not a shift.", labels={"D": "D", "S": "S"}),
 shift("E-2.1-02", "Incomes rise, and restaurant meals are a normal good. Think about the market for restaurant meals.", "D", "right",
   "For a normal good, higher income raises demand at every price: the demand curve shifts right."),
 shift("E-2.1-03", "The price of coffee rises sharply. Think about the market for tea (a substitute).", "D", "right",
   "Consumers switch from coffee to tea, so demand for tea rises at every price."),
 shift("E-2.1-04", "The price of petrol rises sharply. Think about the market for large cars (a complement).", "D", "left",
   "Cars and petrol are used together; more expensive petrol lowers demand for large cars."),
 classify("E-2.1-05", "Does each event cause a movement along or a shift of the demand curve for bread?", [("mv", "Movement along"), ("sh", "Shift")], [
   ("The price of bread rises", "mv", "Own price → change in quantity demanded."),
   ("A health report says bread is good for you", "sh", "Tastes change → demand shifts right."),
   ("The population of the city grows", "sh", "More consumers → demand shifts right."),
   ("A bakery cuts the price of bread", "mv", "Own price → movement."),
   ("Consumers expect bread prices to rise next month", "sh", "Expectations → demand shifts right now.")]),
 mcq("E-2.1-06", "When incomes rise, demand for an inferior good:", [
   ("Falls", True, "Consumers switch to better alternatives."), ("Rises", False, "That is a normal good."),
   ("Is unchanged", False, "Income affects demand."), ("Becomes perfectly elastic", False, "Elasticity is not the point here.")]),
 mcq("E-2.1-07", "Which is the best explanation of the substitution effect of a price fall?", [
   ("The good becomes cheaper relative to substitutes, so consumers switch towards it", True, "Relative price changes."),
   ("Consumers' real income rises, so they can buy more", False, "That is the income effect."),
   ("Each extra unit gives less satisfaction", False, "That is diminishing marginal utility."),
   ("The supply curve shifts right", False, "Demand theory, not supply.")], hl=True),
 numeric("E-2.1-08", "Three consumers make up a market. At a price of ${p}, Aigerim buys {a} units, Bolat buys {b} units and Dana buys {c} units. Calculate market demand at this price.",
   {"p": [2, 9, 1], "a": [1, 8, 1], "b": [0, 6, 1], "c": [2, 10, 1]}, answer="a+b+c", dp=0,
   solution="Market demand is the horizontal sum of individual demands: {a} + {b} + {c} = **{=a+b+c|0}** units."),
 numeric("E-2.1-09", "Demand is **Qd = {a} − {b}P**. Calculate the quantity demanded when P = {p}.",
   {"a": [60, 200, 10], "b": [2, 8, 1], "p": [2, 6, 1]}, require=["a - b*p > 0"], answer="a - b*p", dp=0,
   solution="Qd = {a} − {b} × {p} = **{=a-b*p|0}**."),
]
e21 = [
 {"id": "E-2.1-P2a", "paper": "short", "kind": "short", "marks": 4, "diagram": True, "minWords": 60,
  "title": "Short answer: movement or shift?",
  "prompt": "Using a diagram, explain the difference between a change in quantity demanded and a change in demand. [4]",
  "keyTerms": ["quantity demanded", "demand", "price", "movement", "shift", "determinant|income|tastes|substitute|complement"],
  "checklist": [check("c1", "My diagram(s) show a movement along D (price change) and a shift of D (non-price change)."),
                check("c2", "I state that a change in the good's own price changes quantity demanded, and give an example of a non-price determinant that shifts demand.")],
  "model": "A **change in quantity demanded** is caused only by a change in the good's own price and is shown as a **movement along** the demand curve: a fall in price from P1 to P2 raises quantity demanded from Q1 to Q2. A **change in demand** is caused by a change in a non-price determinant, such as income, tastes or the price of a substitute, and is shown as a **shift** of the whole curve: for example, higher income shifts demand for a normal good from D1 to D2, so more is bought at every price."},
]

# ---------------- 2.2 Supply
n22 = [
 {"id": "law", "title": "The law of supply", "body":
  "**Supply** is the quantity of a good that firms are **willing and able** to produce at different prices, over a period of time, ceteris paribus.\n\n"
  "The **law of supply**: as price rises, quantity supplied rises, ceteris paribus. The supply curve slopes **upward**, because a higher price makes it profitable to produce more, and to cover the higher costs of extra output.\n\n"
  "**Market supply** is the horizontal sum of all firms' supply."},
 {"id": "move", "title": "Movements along vs shifts of the supply curve", "body":
  "- A change in the **good's own price** → **movement along** supply (change in **quantity supplied**).\n"
  "- A change in **any other factor** → **shift** of supply (change in **supply**).",
  "diagrams": [sup_shift]},
 {"id": "det", "title": "Non-price determinants of supply", "body":
  "- **Costs of factors of production** (wages, raw materials, energy): higher costs → supply falls (shift left).\n"
  "- **Technology**: better technology lowers costs → supply rises.\n"
  "- **Prices of related goods**: in **competitive supply** (a farmer can grow wheat or barley), a rise in the price of barley lowers the supply of wheat; in **joint supply** (beef and leather), more beef means more leather.\n"
  "- **Expectations** of future prices.\n"
  "- **Indirect taxes** (supply falls) and **subsidies** (supply rises): see 2.7.\n"
  "- **Government regulations**.\n"
  "- **Supply shocks**: weather, natural disasters, war.\n"
  "- **Number of firms** in the market."},
 {"id": "hl", "hl": True, "title": "HL: why the supply curve slopes up", "body":
  "In the **short run**, a firm has at least one fixed factor (its factory). Adding more of a variable factor (workers) to a fixed factor eventually gives smaller and smaller additions to output: the **law of diminishing marginal returns**. So each extra unit costs more to make: **increasing marginal costs**. Firms will supply more only at a higher price that covers the higher marginal cost, which is why the supply curve slopes upward."},
]
t22 = [
 {"term": "Supply", "def": "The quantity of a good firms are willing and able to produce at different prices over a period of time, ceteris paribus."},
 {"term": "Law of supply", "def": "Quantity supplied varies directly with price, ceteris paribus."},
 {"term": "Joint supply", "def": "Two goods produced together, so producing more of one means more of the other (beef and leather)."},
 {"term": "Competitive supply", "def": "Goods that compete for the same resources, so producing more of one means less of the other."},
 {"term": "Supply shock", "def": "An unexpected event, such as bad weather, that suddenly changes supply."},
 {"term": "Law of diminishing marginal returns", "def": "As more of a variable factor is added to a fixed factor, the extra output from each additional unit eventually falls.", "hl": True},
]
i22 = [
 shift("E-2.2-01", "Wages of factory workers in the textile industry rise. Think about the market for clothing.", "S", "left", "Higher costs of production reduce supply at every price: supply shifts left."),
 shift("E-2.2-02", "New irrigation technology raises wheat yields. Think about the market for wheat.", "S", "right", "Better technology lowers costs per unit, so supply shifts right."),
 shift("E-2.2-03", "The price of apples rises. Think about the market for apples.", "none", None, "Own price → movement along the supply curve (quantity supplied rises), not a shift."),
 shift("E-2.2-04", "A drought destroys a large part of the harvest. Think about the market for potatoes.", "S", "left", "A negative supply shock: supply shifts left."),
 classify("E-2.2-05", "Does each event increase or decrease the supply of beef?", [("inc", "Supply increases"), ("dec", "Supply decreases")], [
   ("The price of cattle feed falls", "inc", "Lower costs."),
   ("A new tax is placed on beef producers", "dec", "A tax acts like a higher cost."),
   ("The government gives cattle farmers a subsidy", "inc", "A subsidy lowers costs."),
   ("A disease kills a large share of cattle", "dec", "A supply shock."),
   ("New firms enter the beef industry", "inc", "More producers.")]),
 mcq("E-2.2-06", "Beef and leather are in joint supply. If demand for beef rises, the supply of leather will:", [
   ("Increase", True, "Producing more beef automatically produces more hides."), ("Decrease", False, "That would be competitive supply."),
   ("Not change", False, "They are produced together."), ("Become perfectly inelastic", False, "Not related.")]),
 mcq("E-2.2-07", "Why do marginal costs rise in the short run?", [
   ("Diminishing marginal returns: extra workers added to fixed capital add less and less output", True, "So each extra unit costs more."),
   ("Because firms always pay higher wages to new workers", False, "Not the reason in the theory."),
   ("Because demand rises", False, "Costs come from production."),
   ("Because all factors are variable in the short run", False, "In the short run at least one factor is fixed.")], hl=True),
 numeric("E-2.2-08", "Supply is **Qs = {c} + {d}P**. Calculate the quantity supplied when P = {p}.", {"c": [-30, 10, 10], "d": [2, 8, 1], "p": [5, 15, 1]},
   require=["c + d*p > 0"], answer="c + d*p", dp=0, solution="Qs = {c} + {d} × {p} = **{=c+d*p|0}**."),
]

# ---------------- 2.3 Equilibrium
n23 = [
 {"id": "eq", "title": "Market equilibrium", "body":
  "**Equilibrium** is where quantity demanded equals quantity supplied: there is no tendency for the price to change.\n\n"
  "- Above Pe, quantity supplied exceeds quantity demanded: **excess supply** (surplus). Firms cut prices to sell stock, and price falls back to Pe.\n"
  "- Below Pe, quantity demanded exceeds quantity supplied: **excess demand** (shortage). Buyers compete and price rises to Pe.",
  "diagrams": [eq]},
 {"id": "change", "title": "Changes in equilibrium", "body":
  "A shift in demand or supply creates excess demand or supply at the old price, and the price moves to a new equilibrium. Four basic cases:\n\n"
  "- Demand rises → P rises, Q rises. Demand falls → P falls, Q falls.\n"
  "- Supply rises → P falls, Q rises. Supply falls → P rises, Q falls.\n\n"
  "Always say which curve shifts, why, and then trace the movement along the *other* curve."},
 {"id": "pm", "title": "The price mechanism: signal, incentive, rationing", "body":
  "Prices allocate resources without central planning:\n\n"
  "- **Signalling**: a rising price tells producers that consumers want more and tells consumers the good has become scarcer.\n"
  "- **Incentive**: a higher price gives producers a reason (more profit) to produce more, and consumers a reason to buy less.\n"
  "- **Rationing**: when a good becomes scarcer, a higher price rations it to those most willing and able to pay.\n\n"
  "This is how the market answers the basic economic questions (what, how, for whom)."},
 {"id": "surplus", "title": "Consumer surplus, producer surplus and allocative efficiency", "body":
  "- **Consumer surplus (CS)**: the difference between what consumers are willing to pay (the demand curve) and what they actually pay (the price). The area under demand and above price.\n"
  "- **Producer surplus (PS)**: the difference between the price producers receive and the lowest price they would accept (the supply curve). The area above supply and below price.\n"
  "- **Social (community) surplus** = CS + PS.",
  "diagrams": [surplus],
  "after": "The demand curve shows **marginal benefit (MB)** and, with no externalities, the supply curve shows **marginal cost (MC)**. At equilibrium MB = MC, social surplus is **maximised** and resources are allocated efficiently: **allocative efficiency**. Producing more or less than Qe would reduce social surplus."},
 {"id": "calc", "hl": True, "title": "HL: calculating CS and PS", "body":
  "Both are triangles at equilibrium: area = ½ × base × height.\n\n"
  "**Worked example (Hypothetical data)**: Qd = 100 − 2P and Qs = −20 + 4P.\n"
  "Equilibrium: 100 − 2P = −20 + 4P → P = 20, Q = 60.\n"
  "Demand meets the price axis where Qd = 0: P = 50. Supply meets it where Qs = 0: P = 5.\n"
  "CS = ½ × 60 × (50 − 20) = **900**. PS = ½ × 60 × (20 − 5) = **450**. Social surplus = 1,350."},
]
t23 = [
 {"term": "Equilibrium", "def": "The price and quantity at which quantity demanded equals quantity supplied, with no tendency to change."},
 {"term": "Excess demand (shortage)", "def": "Quantity demanded is greater than quantity supplied at the current price."},
 {"term": "Excess supply (surplus)", "def": "Quantity supplied is greater than quantity demanded at the current price."},
 {"term": "Price mechanism", "def": "The way prices signal, give incentives and ration, allocating resources through markets."},
 {"term": "Consumer surplus", "def": "The difference between what consumers are willing to pay and what they actually pay."},
 {"term": "Producer surplus", "def": "The difference between the price producers receive and the lowest price they would accept."},
 {"term": "Social (community) surplus", "def": "Consumer surplus plus producer surplus."},
 {"term": "Allocative efficiency", "def": "Output where marginal benefit equals marginal cost, so social surplus is maximised."},
]
i23 = [
 mcq("E-2.3-01", "At a price above equilibrium, there is:", [
   ("Excess supply, so the price tends to fall", True, "Firms cannot sell all they produce and cut prices."),
   ("Excess demand, so the price tends to rise", False, "That is below equilibrium."),
   ("No pressure on price", False, "Only at equilibrium."),
   ("A shift of demand to the left", False, "Price changes cause movements, not shifts.")]),
 classify("E-2.3-02", "What happens to the equilibrium price and quantity?", [("pu_qu", "P up, Q up"), ("pd_qd", "P down, Q down"), ("pd_qu", "P down, Q up"), ("pu_qd", "P up, Q down")], [
   ("Demand rises", "pu_qu", "Excess demand at the old price pushes price up; quantity supplied rises along S."),
   ("Supply rises", "pd_qu", "Excess supply at the old price pushes price down; quantity demanded rises along D."),
   ("Demand falls", "pd_qd", "Excess supply at the old price."),
   ("Supply falls", "pu_qd", "Excess demand at the old price.")]),
 shift("E-2.3-03", "A popular film makes cycling fashionable. Think about the market for bicycles. (Watch what happens to price and quantity.)", "D", "right",
   "Tastes change, demand shifts right: the new equilibrium has a higher price and quantity."),
 match("E-2.3-04", "Match each function of the price mechanism to an example.", [
   ("Signalling", "Rising flour prices tell bakers that wheat has become scarcer"),
   ("Incentive", "Higher cotton prices encourage farmers to plant more cotton"),
   ("Rationing", "High concert ticket prices limit tickets to those most willing to pay")]),
 area("E-2.3-05", "Click the area that shows **consumer surplus**.", cs_click, ["A"], "Consumer surplus is the area below demand (what consumers are willing to pay) and above the price they pay: triangle A."),
 area("E-2.3-06", "Click the area that shows **producer surplus**.", cs_click, ["B"], "Producer surplus is the area above supply (the lowest price producers would accept) and below the price: triangle B."),
 mcq("E-2.3-07", "Why is social surplus maximised at the competitive equilibrium (with no externalities)?", [
   ("Because marginal benefit equals marginal cost at Qe", True, "Each unit up to Qe adds more benefit than cost; units beyond cost more than they are worth."),
   ("Because consumer surplus is largest there", False, "Consumer surplus alone would be larger at a lower price."),
   ("Because firms earn the highest possible profit there", False, "A monopolist would restrict output for higher profit."),
   ("Because price is lowest there", False, "Not true.")]),
 numeric("E-2.3-08", "Demand: **Qd = {a} − {b}P**. Supply: **Qs = {c} + {d}P**.",
   {"a": [80, 160, 10], "b": [1, 4, 1], "c": [-30, 0, 10], "d": [1, 5, 1]},
   derive={"pe": "(a - c)/(b + d)", "qe": "a - b*(a - c)/(b + d)"},
   parts=[{"label": "Equilibrium price", "answer": "pe"}, {"label": "Equilibrium quantity", "answer": "qe"}],
   solution="Set Qd = Qs: {a} − {b}P = {c} + {d}P → {=a-c} = {=b+d}P → **P = {=pe}**. Q = {a} − {b} × {=pe} = **{=qe}**."),
 numeric("E-2.3-09", "Demand: **Qd = {a} − {b}P**. Supply: **Qs = {c} + {d}P**. Calculate consumer and producer surplus at equilibrium.",
   {"a": [80, 160, 10], "b": [1, 4, 1], "c": [-30, -10, 10], "d": [1, 5, 1]},
   derive={"pe": "(a - c)/(b + d)", "qe": "a - b*(a - c)/(b + d)", "pmax": "a/b", "pmin": "-c/d"},
   parts=[{"label": "Consumer surplus", "answer": "0.5*qe*(pmax - pe)"}, {"label": "Producer surplus", "answer": "0.5*qe*(pe - pmin)"}],
   solution="Equilibrium: P = {=pe}, Q = {=qe}. Demand meets the price axis at P = {a} ÷ {b} = {=pmax}; supply at P = {=pmin}. CS = ½ × {=qe} × ({=pmax} − {=pe}) = **{=0.5*qe*(pmax-pe)}**. PS = ½ × {=qe} × ({=pe} − {=pmin}) = **{=0.5*qe*(pe-pmin)}**.", hl=True),
]
e23 = [
 {"id": "E-2.3-P1a", "paper": "P1", "kind": "p1a", "marks": 10, "minutes": 20, "minWords": 250, "diagram": True,
  "title": "Paper 1 (a): the price mechanism",
  "prompt": "Using a diagram, explain how the price mechanism allocates resources when demand for a good increases. [10]",
  "keyTerms": ["price mechanism", "demand", "excess demand|shortage", "signal|signalling", "incentive", "rationing|ration", "equilibrium", "resources|allocation|allocate"],
  "defineTerm": "price mechanism",
  "checklist": [check("def", "I define the price mechanism (and equilibrium)."),
                check("diag", "My diagram shows D shifting right, excess demand at the old price, and the new equilibrium (higher P and Q)."),
                check("three", "I explain all three functions: signalling, incentive and rationing, in this example."),
                check("res", "I explain how resources move into producing this good.")],
  "model":
  "The **price mechanism** is the system in which the forces of demand and supply determine prices, and those prices allocate resources between different uses. **Equilibrium** is where quantity demanded equals quantity supplied.\n\n"
  "Suppose tastes change and consumers want more electric scooters. In the diagram, demand shifts right from D1 to D2. At the original price P1, quantity demanded is now greater than quantity supplied: there is **excess demand**. Buyers compete for the limited scooters, and the price rises.\n\n"
  "The rising price performs three functions. First, it is a **signal**: it tells producers that consumers value scooters more than before, and tells consumers that scooters have become scarcer. Second, it is an **incentive**: at the higher price, producing scooters is more profitable, so existing firms expand output and new firms may enter, a movement up the supply curve. At the same time the higher price gives consumers an incentive to economise, a movement up along D2. Third, the price **rations** the scooters: they go to the consumers who are most willing and able to pay.\n\n"
  "The price keeps rising until the excess demand is removed at the new equilibrium P2 and Q2, where quantity demanded again equals quantity supplied. Both price and quantity are higher than before.\n\n"
  "In this way, without any central decision, more labour, capital and materials are drawn into scooter production and away from goods consumers now value less. The price mechanism has reallocated resources to reflect consumers' preferences."},
]
save({"id": "E-2.1", "intro": "What determines how much consumers buy, and the difference between a movement along and a shift of the demand curve.",
      "misconception": {"wrong": "A fall in a good's price shifts its demand curve to the right.", "right": "A change in the good's own price moves you along the curve (quantity demanded). Only non-price factors shift the curve."},
      "notes": n21, "keyTerms": t21, "items": i21, "exam": e21})
save({"id": "E-2.2", "intro": "What determines how much firms produce, and the difference between a movement along and a shift of the supply curve.",
      "misconception": {"wrong": "When price rises, supply increases (the supply curve shifts right).", "right": "A higher price increases quantity supplied: a movement along the curve. Supply shifts only when costs, technology or other non-price factors change."},
      "notes": n22, "keyTerms": t22, "items": i22, "exam": []})
save({"id": "E-2.3", "intro": "How demand and supply set the market price, how the price mechanism allocates resources, and why the competitive equilibrium is allocatively efficient. HL adds surplus calculations.",
      "misconception": {"wrong": "When demand increases, the price rises, so supply increases too (the supply curve shifts).", "right": "When demand shifts, the price change causes a movement along the supply curve. Supply itself has not changed."},
      "notes": n23, "keyTerms": t23, "items": i23, "exam": e23})
