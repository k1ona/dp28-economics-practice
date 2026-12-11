import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

def L(id, label, color, p1, p2, dash=False):
    d = {"id": id, "label": label, "color": color, "pts": [p1, p2]}
    if dash: d["dash"] = True
    return d
el_in = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Elastic (flat) and inelastic (steep) demand",
  "lines": [L("De", "D elastic", "d", [0, 6], [10, 3]), L("Di", "D inelastic", "s", [3, 10], [6, 0])]}
extremes = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Perfectly inelastic (PED = 0), perfectly elastic (PED = ∞) and unit elastic demand",
  "lines": [L("v", "PED = 0", "s", [3, 0], [3, 9.5]), L("h", "PED = ∞", "d", [0, 7], [9.5, 7])]}
linear = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "PED changes along a straight-line demand curve",
  "lines": [L("D", "D", "d", [0, 9], [11.25, 0])], "points": [{"x": 5.625, "y": 4.5, "label": "|PED| = 1 (midpoint)", "guide": False}],
  "marks": [{"x": 2.5, "y": 8.6, "text": "|PED| > 1 (elastic)", "anchor": "start"}, {"x": 8, "y": 2.4, "text": "|PED| < 1", "anchor": "start"}]}
pes = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Supply curves through the origin are unit elastic; steep is inelastic; flat is elastic",
  "lines": [L("u", "PES = 1", "x", [0, 0], [9, 9]), L("i", "PES < 1", "s", [1, 0], [5, 10]), L("e", "PES > 1", "d", [0, 2], [10, 5])]}

n25 = [
 {"id": "ped", "title": "Price elasticity of demand (PED)", "body":
  "**PED** measures how responsive quantity demanded is to a change in the good's own price.\n\n"
  "**PED = %Δ quantity demanded ÷ %Δ price**, where %Δ (percentage change) = (new − old) ÷ old × 100.\n\n"
  "PED is negative (law of demand); economists usually look at its absolute value:\n\n"
  "- |PED| > 1: **elastic**. Quantity changes by a larger percentage than price.\n"
  "- |PED| < 1: **inelastic**.\n"
  "- |PED| = 1: **unit elastic**.\n"
  "- PED = 0: **perfectly inelastic** (vertical demand). PED = ∞: **perfectly elastic** (horizontal demand).",
  "diagrams": [el_in, extremes],
  "after": "Careful: slope is not elasticity. Comparing two curves on the same axes, the flatter one is more elastic at a given price, but along one straight line, PED changes (HL)."},
 {"id": "det", "title": "Determinants of PED", "body":
  "- **Number and closeness of substitutes**: more and closer substitutes → more elastic. This is the most important determinant.\n"
  "- **Necessity or luxury**: necessities are inelastic.\n"
  "- **Proportion of income spent on the good**: a small share (salt) → inelastic.\n"
  "- **Time**: demand becomes more elastic over time as people find alternatives.\n"
  "- **Addictive or habit-forming goods** are inelastic.\n"
  "- **Definition of the market**: demand for 'fuel' is inelastic; demand for one brand of petrol is elastic."},
 {"id": "tr", "title": "PED and total revenue", "body":
  "**Total revenue (TR) = P × Q.**\n\n"
  "- If demand is **elastic**, a price cut **raises** TR (quantity rises by a larger %), and a price rise lowers it.\n"
  "- If demand is **inelastic**, a price rise **raises** TR, and a price cut lowers it.\n"
  "- If unit elastic, TR does not change.\n\n"
  "**Why it matters**: firms use PED in pricing decisions; governments tax goods with inelastic demand (fuel, tobacco) because revenue is large and stable, but such taxes change consumption little (see 2.7)."},
 {"id": "linear", "hl": True, "title": "HL: PED along a straight-line demand curve; primary commodities", "body":
  "Along a straight-line demand curve the slope is constant but PED is not: at high prices and low quantities, a given price change is a small % of the price but a large % of the quantity, so demand is **elastic**; at low prices it is **inelastic**; at the midpoint |PED| = 1.",
  "diagrams": [linear],
  "after": "**Primary commodities** (food, metals, oil) usually have **low PED**: they are necessities or inputs with few substitutes. So supply shocks (a bad harvest) cause large price swings and unstable incomes for producers, a key issue for commodity-exporting countries such as Kazakhstan (oil, metals, wheat)."},
 {"id": "yed", "title": "Income elasticity of demand (YED)", "body":
  "**YED** measures how responsive demand is to a change in income.\n\n"
  "**YED = %Δ quantity demanded ÷ %Δ income.**\n\n"
  "- YED > 0: **normal good**. 0 < YED < 1: **necessity** (income-inelastic). YED > 1: **luxury** (income-elastic).\n"
  "- YED < 0: **inferior good**.\n\n"
  "An **Engel curve** plots quantity demanded against income: it slopes up for normal goods and bends backward/down for inferior goods."},
 {"id": "yedhl", "hl": True, "title": "HL: why YED matters for firms and the economy", "body":
  "- **Firms**: in a boom, demand for luxuries (YED > 1) grows fastest; in a recession, inferior goods sell better. Firms plan output and product ranges accordingly.\n"
  "- **Sectoral change**: as incomes grow, the share of spending on primary products (low YED, mainly food) falls, while the shares of manufactured goods and services (higher YED) rise. Economies therefore shift from agriculture towards manufacturing and services, and countries that depend on primary exports face slower growth in demand for their products."},
]
t25 = [
 {"term": "Price elasticity of demand (PED)", "def": "The responsiveness of quantity demanded to a change in the good's own price: %ΔQd ÷ %ΔP."},
 {"term": "Elastic demand", "def": "Demand where the percentage change in quantity is larger than the percentage change in price (|PED| > 1)."},
 {"term": "Inelastic demand", "def": "Demand where the percentage change in quantity is smaller than the percentage change in price (|PED| < 1)."},
 {"term": "Unit elastic demand", "def": "Demand where the percentage change in quantity equals the percentage change in price (|PED| = 1)."},
 {"term": "Total revenue", "def": "Price × quantity sold."},
 {"term": "Income elasticity of demand (YED)", "def": "The responsiveness of demand to a change in income: %ΔQd ÷ %ΔY."},
 {"term": "Luxury (income-elastic) good", "def": "A normal good with YED greater than 1."},
 {"term": "Necessity (income-inelastic) good", "def": "A normal good with YED between 0 and 1."},
 {"term": "Engel curve", "def": "A curve showing the relationship between income and quantity demanded of a good."},
 {"term": "Primary commodities", "def": "Raw materials and agricultural products such as oil, metals and wheat.", "hl": True},
]
i25 = [
 numeric("E-2.5-01", "The price of a good rises from ${p1} to ${p2}. Quantity demanded falls from {q1} to {q2} units. Calculate PED.",
   {"p1": [10, 40, 2], "rise": [10, 40, 5], "q1": [100, 400, 20], "fallpct": [5, 60, 5]},
   derive={"p2": "p1*(1 + rise/100)", "q2": "q1*(1 - fallpct/100)"}, answer="-(fallpct)/(rise)",
   tol={"abs": 0.011}, note="Round to 2 decimal places. Include the minus sign.",
   solution="%ΔQd = ({=q2} − {q1}) ÷ {q1} × 100 = −{fallpct}%. %ΔP = ({=p2} − {p1}) ÷ {p1} × 100 = +{rise}%. PED = −{fallpct} ÷ {rise} = **{=-fallpct/rise}**. If the absolute value is above 1, demand is elastic; below 1, inelastic."),
 mcq("E-2.5-02", "PED for a good is −0.4. If the price rises by 10%, quantity demanded will:", [
   ("Fall by 4%", True, "%ΔQd = PED × %ΔP = −0.4 × 10 = −4%."), ("Fall by 40%", False, "Multiply, don't divide: −0.4 × 10."),
   ("Rise by 4%", False, "A price rise lowers quantity demanded."), ("Fall by 25%", False, "10 ÷ 0.4 is the wrong operation.")]),
 classify("E-2.5-03", "Is demand likely to be elastic or inelastic?", [("el", "Elastic"), ("in", "Inelastic")], [
   ("Salt", "in", "Tiny share of income, no close substitutes."), ("One brand of bottled water", "el", "Many close substitutes."),
   ("Cigarettes", "in", "Addictive."), ("Foreign holidays", "el", "Luxury, large share of income."),
   ("Petrol (all brands) in the short run", "in", "Few substitutes in the short run."), ("Petrol at one particular station", "el", "Other stations are close substitutes.")]),
 classify("E-2.5-04", "What happens to total revenue?", [("up", "TR rises"), ("down", "TR falls"), ("same", "TR unchanged")], [
   ("Price rises, demand is inelastic", "up", "Quantity falls by a smaller % than price rises."),
   ("Price falls, demand is elastic", "up", "Quantity rises by a larger %."),
   ("Price rises, demand is elastic", "down", "Quantity falls by a larger %."),
   ("Price falls, demand is inelastic", "down", "Quantity rises by a smaller %."),
   ("Price rises, demand is unit elastic", "same", "The two % changes cancel out.")]),
 numeric("E-2.5-05", "Average income rises by {y}%. Demand for a good changes by {d}%. Calculate YED.",
   {"y": [2, 10, 1], "d": [-12, 24, 2]}, require=["d != 0"], answer="d/y", tol={"abs": 0.011},
   solution="YED = %ΔQd ÷ %ΔY = {d} ÷ {y} = **{=d/y}**. YED > 1: luxury; 0–1: necessity; < 0: inferior."),
 classify("E-2.5-06", "Classify each good by its YED.", [("lux", "Luxury (YED > 1)"), ("nec", "Necessity (0 < YED < 1)"), ("inf", "Inferior (YED < 0)")], [
   ("YED = 1.8", "lux", ""), ("YED = 0.3", "nec", ""), ("YED = −0.6", "inf", ""), ("Demand rises by 2% when income rises by 5%", "nec", "YED = 0.4."),
   ("Demand rises by 12% when income rises by 4%", "lux", "YED = 3."), ("Demand falls by 3% when income rises by 6%", "inf", "YED = −0.5.")]),
 mcq("E-2.5-07", "Why does PED change along a straight-line demand curve?", [
   ("Because the same absolute changes in P and Q are different percentages at different points", True, "At high prices a change in P is a small % and a change in Q a large %: elastic."),
   ("Because the slope changes along the line", False, "A straight line has a constant slope."),
   ("Because consumers' incomes change", False, "Income is held constant."),
   ("It does not change", False, "It does: elastic at the top, inelastic at the bottom.")], hl=True),
 mcq("E-2.5-08", "Why do the prices of primary commodities tend to fluctuate more than prices of manufactured goods?", [
   ("Their demand and supply are both price inelastic, so shifts cause large price changes", True, "With inelastic curves, a shift moves price a lot and quantity little."),
   ("Because they have many substitutes", False, "They have few."),
   ("Because they are luxuries", False, "They are mostly necessities or inputs."),
   ("Because governments set their prices", False, "Most are traded on world markets.")], hl=True),
]
e25 = [
 {"id": "E-2.5-P1a", "paper": "P1", "kind": "p1a", "marks": 10, "minutes": 20, "minWords": 250, "diagram": True,
  "title": "Paper 1 (a): PED and total revenue",
  "prompt": "Explain why a firm should consider the price elasticity of demand for its product before changing its price. [10]",
  "keyTerms": ["price elasticity of demand|PED", "elastic", "inelastic", "total revenue|revenue", "substitutes", "percentage change|%", "quantity demanded"],
  "defineTerm": "price elasticity of demand",
  "checklist": [check("def", "I define PED and give the formula."),
                check("diag", "I include diagrams of elastic and inelastic demand showing the change in total revenue (areas)."),
                check("tr", "I explain the effect of a price change on total revenue for elastic and for inelastic demand."),
                check("det", "I explain at least one determinant of PED that the firm should consider (e.g. substitutes).")],
  "model":
  "**Price elasticity of demand (PED)** measures how responsive quantity demanded is to a change in a good's own price: PED = %Δ quantity demanded ÷ %Δ price. Demand is elastic when |PED| > 1 and inelastic when |PED| < 1.\n\n"
  "A firm cares about **total revenue (TR)**, which equals price × quantity. Whether a price change raises or lowers TR depends on PED.\n\n"
  "If demand is **elastic**, for example because the product has many close substitutes, a price rise causes a proportionately larger fall in quantity demanded. In the elastic-demand diagram, the revenue gained from the higher price on the units still sold (a small rectangle) is smaller than the revenue lost on the units no longer sold (a larger rectangle), so TR falls. A firm facing elastic demand should therefore consider **lowering** its price: quantity demanded would rise by a larger percentage and TR would increase.\n\n"
  "If demand is **inelastic**, for example for a necessity or a habit-forming good with few substitutes, a price rise causes only a small percentage fall in quantity demanded. In the inelastic-demand diagram, the revenue gained from the higher price is greater than the revenue lost from lower sales, so TR rises. A firm facing inelastic demand can **raise** its price to increase revenue, while a price cut would reduce TR.\n\n"
  "Before changing its price, the firm should therefore estimate its PED, considering how many substitutes its product has, what share of consumers' income it takes and the time period, since demand becomes more elastic over time. Without this knowledge a firm could cut its price and see its revenue fall, or raise it and lose most of its customers."},
]

n26 = [
 {"id": "pes", "title": "Price elasticity of supply (PES)", "body":
  "**PES** measures how responsive quantity supplied is to a change in the good's price.\n\n"
  "**PES = %Δ quantity supplied ÷ %Δ price.** PES is positive.\n\n"
  "- PES > 1: **elastic**; PES < 1: **inelastic**; PES = 1: **unit elastic** (any straight line through the origin).\n"
  "- PES = 0: **perfectly inelastic** (vertical supply: a fixed quantity, such as seats in a stadium on match day). PES = ∞: **perfectly elastic** (horizontal supply).",
  "diagrams": [pes]},
 {"id": "det", "title": "Determinants of PES", "body":
  "- **Time**: supply is more elastic in the **long run**, when firms can build factories and train workers. In the very short run, supply may be perfectly inelastic.\n"
  "- **Mobility of factors of production**: if resources can easily move between uses, supply is elastic.\n"
  "- **Spare capacity**: firms with unused machinery and workers can raise output quickly.\n"
  "- **Ability to store stock**: storable goods (tinned food) have more elastic supply than perishable goods (fresh flowers).\n"
  "- **Rate at which costs rise** as output increases."},
 {"id": "hl", "hl": True, "title": "HL: why primary commodities have low PES", "body":
  "Agricultural products take a long time to grow (a season, or years for orchards), and mines and oil fields take years to develop, so primary-commodity supply is **inelastic**, especially in the short run. Manufactured goods can usually be produced faster by adding shifts or using spare capacity, so their supply is more elastic. Combined with low PED, this explains the volatility of commodity prices."},
]
t26 = [
 {"term": "Price elasticity of supply (PES)", "def": "The responsiveness of quantity supplied to a change in price: %ΔQs ÷ %ΔP."},
 {"term": "Elastic supply", "def": "Quantity supplied changes by a larger percentage than price (PES > 1)."},
 {"term": "Inelastic supply", "def": "Quantity supplied changes by a smaller percentage than price (PES < 1)."},
 {"term": "Spare capacity", "def": "Unused factors of production that allow a firm to increase output quickly."},
]
i26 = [
 numeric("E-2.6-01", "The price of a good rises by {p}%. Quantity supplied rises by {q}%. Calculate PES.", {"p": [5, 25, 5], "q": [2, 40, 2]}, answer="q/p", tol={"abs": 0.011},
   solution="PES = %ΔQs ÷ %ΔP = {q} ÷ {p} = **{=q/p}**. Above 1 = elastic; below 1 = inelastic."),
 classify("E-2.6-02", "Is supply likely to be elastic or inelastic?", [("el", "Elastic"), ("in", "Inelastic")], [
   ("Fresh strawberries in the week before a holiday", "in", "Cannot be grown faster; perishable."), ("T-shirts from a factory with spare capacity", "el", "Output can be raised quickly."),
   ("Apartments in Astana over the next month", "in", "Building takes years."), ("Apartments in Astana over the next ten years", "el", "In the long run new buildings can be built."),
   ("Tinned food that can be stored", "el", "Stocks can be released when price rises.")]),
 mcq("E-2.6-03", "Supply of most goods is more elastic in the long run because:", [
   ("Firms have time to change all their factors of production, such as building new factories", True, "All factors are variable in the long run."),
   ("Consumers have more time to find substitutes", False, "That is about PED."), ("Prices are fixed in the long run", False, "No."), ("Costs always fall in the long run", False, "Not necessarily.")]),
 mcq("E-2.6-04", "A straight-line supply curve that starts from the origin has a PES of:", [
   ("1 at every point", True, "Percentage changes in P and Q are always equal along a line through the origin."), ("0", False, "That is a vertical line."),
   ("Infinity", False, "That is horizontal."), ("It depends on the slope", False, "Any line through the origin is unit elastic.")]),
 mcq("E-2.6-05", "Why is the supply of coffee beans price inelastic in the short run?", [
   ("Coffee plants take several years to start producing", True, "Growers cannot respond quickly to a higher price."), ("Coffee has many substitutes", False, "That is about demand."),
   ("Coffee is a luxury good", False, "YED, not PES."), ("Farmers have large spare capacity", False, "That would make supply elastic.")], hl=True),
]
save({"id": "E-2.5", "intro": "How strongly quantity demanded responds to price (PED) and to income (YED), and why it matters for firms, governments and whole economies.",
      "misconception": {"wrong": "A steep demand curve and an inelastic demand curve are always the same thing, and PED is constant along a straight line.", "right": "Slope and elasticity differ: along a straight-line demand curve PED falls from elastic at the top to inelastic at the bottom. Also keep the sign: PED is negative, YED can be either sign."},
      "notes": n25, "keyTerms": t25, "items": i25, "exam": e25})
save({"id": "E-2.6", "intro": "How strongly quantity supplied responds to a change in price, and why it depends so much on time.",
      "misconception": {"wrong": "PES is negative, like PED.", "right": "PES is positive: a higher price leads to a higher quantity supplied."},
      "notes": n26, "keyTerms": t26, "items": i26, "exam": []})
