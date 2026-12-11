import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

# ---------- cost model used in every 2.11 diagram: TC = 8 + 4q - q^2 + 0.1q^3 (hypothetical)
MC = lambda q: 0.3*q*q - 2*q + 4
AVC = lambda q: 0.1*q*q - q + 4
ATC = lambda q: AVC(q) + 8/q
def solve(f, a, b):
    for _ in range(80):
        m = (a+b)/2
        if f(a)*f(m) <= 0: b = m
        else: a = m
    return (a+b)/2
q_min = solve(lambda q: MC(q) - ATC(q), 4, 9)       # minimum ATC
p_lr = ATC(q_min)
mc_c = curve("MC", "MC", "s", MC, 0.6, 9.2)
atc_c = curve("ATC", "ATC", "x", ATC, 1.4, 9.6)

# Perfect competition, long run: P = min ATC
pc_lr = diagram("Perfect competition: the firm in long-run equilibrium (normal profit)",
  [mc_c, atc_c, line("AR", "P = AR = MR", "d", [0, p_lr], [9.6, p_lr])], xLabel="Output", yLabel="Price, costs",
  points=[pt(q_min, p_lr, "q*", "P")])
# Short run with abnormal profit at P = 5
P_sr = 5; q_sr = solve(lambda q: MC(q) - P_sr, 4, 10); c_sr = ATC(q_sr)
pc_sr = diagram("Perfect competition: short-run abnormal profit when price is above average cost",
  [mc_c, atc_c, line("AR", "P = AR = MR", "d", [0, P_sr], [9.6, P_sr])], xLabel="Output", yLabel="Price, costs",
  points=[pt(q_sr, P_sr, "q1", "P1"), pt(q_sr, c_sr, None, "ATC")],
  regions=[{"id": "PR", "pts": [[0, c_sr], [q_sr, c_sr], [q_sr, P_sr], [0, P_sr]], "shade": True, "fill": "b", "tag": "Abnormal profit"}])
# Monopoly: D = AR: P = 9 - 0.8q, MR = 9 - 1.6q
AR = lambda q: 9 - 0.8*q; MR = lambda q: 9 - 1.6*q
q_m = solve(lambda q: MR(q) - MC(q), 1, 8); p_m = AR(q_m); c_m = ATC(q_m)
q_c = solve(lambda q: AR(q) - MC(q), 3, 9); p_c = AR(q_c)
mono_regions = [{"id": "PR", "pts": [[0, c_m], [q_m, c_m], [q_m, p_m], [0, p_m]], "fill": "b", "tag": "Profit"},
   {"id": "WL", "pts": [[q_m, p_m]] + [[q_c, p_c]] + [[round(q_c - (q_c-q_m)*i/8, 3), round(MC(q_c - (q_c-q_m)*i/8), 3)] for i in range(1, 9)], "fill": "a", "tag": "WL"},
   {"id": "CS", "pts": [[0, 9], [q_m, p_m], [0, p_m]], "fill": "d", "tag": "CS"}]
mono = diagram("Monopoly: profit maximised where MC = MR; price read from demand (AR)",
  [line("D", "D = AR", "d", [0, 9], [11.25, 0]), line("MR", "MR", "d", [0, 9], [5.625, 0], dash=True), mc_c, atc_c],
  xLabel="Output", yLabel="Price, costs",
  points=[pt(q_m, p_m, "Qm", "Pm"), pt(q_m, c_m, None, "ATC"), pt(q_c, p_c, "Qc", None), pt(q_m, MC(q_m), guide=False)],
  regions=[dict(mono_regions[0], shade=True)])
mono_area = diagram("Monopoly: profit, consumer surplus and welfare loss", mono["lines"], xLabel="Output", yLabel="Price, costs",
  points=mono["points"], regions=mono_regions)
# Monopolistic competition long run: D tangent to ATC
q_t = 4.2; b_t = -(0.2*q_t - 1 - 8/q_t**2); a_t = ATC(q_t) + b_t*q_t   # demand tangent to ATC at q_t
mc_lr = diagram("Monopolistic competition in the long run: demand (AR) just touches ATC, so only normal profit is made",
  [line("D", "D = AR", "d", [0, a_t], [7.5, a_t - b_t*7.5]), line("MR", "MR", "d", [0, a_t], [a_t/(2*b_t), 0], dash=True), mc_c, atc_c],
  xLabel="Output", yLabel="Price, costs", points=[pt(q_t, ATC(q_t), "Q", "P = ATC")])

n211 = [
 {"id": "struct", "title": "Market structures at a glance", "body":
  "Economists classify markets by the **number of firms**, how **similar the products** are, how easy it is to **enter** the market, and how much control firms have over **price**.\n\n"
  "- **Perfect competition**: very many small firms, identical (homogeneous) products, free entry and exit, perfect information. Each firm is a **price taker**.\n"
  "- **Monopolistic competition**: many firms, **differentiated** products (cafés, hairdressers), free entry. Each firm has a little price-setting power.\n"
  "- **Oligopoly**: a **few large, interdependent** firms with **high barriers to entry** (mobile networks, airlines, banks). Each firm's decisions depend on what the others do.\n"
  "- **Monopoly**: a **single firm** (or one with a dominant share) with **no close substitutes** and **high barriers to entry**. A **price maker**.\n\n"
  "**Market power** is a firm's ability to raise price above marginal cost without losing all its customers. More market power usually means higher prices, lower output and a **misallocation of resources**: this is why market power is a market failure."},
 {"id": "costs", "title": "Costs, revenue and profit", "body":
  "- **Short run**: at least one factor (e.g. the factory) is fixed. **Long run**: all factors are variable.\n"
  "- **Fixed costs** do not change with output (rent); **variable costs** do (raw materials). **Total cost (TC)** = fixed + variable.\n"
  "- **Average total cost (ATC)** = TC ÷ q. **Marginal cost (MC)** = the extra cost of producing one more unit.\n"
  "- **Law of diminishing marginal returns**: in the short run, adding more of a variable factor to a fixed factor eventually adds less and less output, so MC starts to rise. MC cuts ATC at its lowest point.\n"
  "- **Total revenue (TR)** = P × q; **average revenue (AR)** = TR ÷ q = price; **marginal revenue (MR)** = the extra revenue from selling one more unit.\n"
  "- **Economic profit** = TR − TC, where costs include the **opportunity cost** of the owners' resources. **Normal profit** is the minimum return that keeps the firm in the industry (economic profit = 0). Anything above it is **abnormal (supernormal) profit**; below it is a **loss**.\n"
  "- **Profit maximisation rule**: produce where **MC = MR**. If MR > MC, one more unit adds more to revenue than to cost, so expand; if MC > MR, cut output."},
 {"id": "pc", "title": "Perfect competition", "body":
  "The market price is set by industry demand and supply; each firm can sell all it wants at that price, so its demand curve is horizontal: **P = AR = MR**. It produces where **MC = MR**.\n\n"
  "**Short run**: if price is above ATC at that output, firms earn **abnormal profit** (shaded rectangle: (P − ATC) × q).",
  "diagrams": [pc_sr],
  "after": "**Long run**: abnormal profit attracts new firms (free entry). Industry supply shifts right, price falls until it equals **minimum ATC**, and only **normal profit** is left. Losses work the other way: firms leave until price rises back to minimum ATC.\n\n"
  "In long-run equilibrium **P = MC** (**allocative efficiency**: the value consumers place on the last unit equals its cost) and **P = minimum ATC** (**productive efficiency**: produced at the lowest possible cost)."},
 {"id": "pclr", "title": "Long-run equilibrium in a diagram", "body": "The firm produces q*, where MC = MR = AR = minimum ATC.", "diagrams": [pc_lr]},
 {"id": "mono", "title": "Monopoly", "body":
  "**Barriers to entry** keep rivals out: **economies of scale** (a big firm's lower average costs), **legal barriers** (patents, licences, state concessions), control of essential resources or networks, brand loyalty and aggressive tactics.\n\n"
  "The monopolist faces the whole **downward-sloping market demand** curve (= AR). To sell one more unit it must cut the price on all units, so **MR lies below AR** (for a straight-line demand curve, MR is twice as steep).\n\n"
  "It produces **Qm where MC = MR** and charges the highest price consumers will pay for that output, **Pm, read from the demand curve**. Because barriers block entry, **abnormal profit can persist in the long run**.",
  "diagrams": [mono],
  "after": "**Consequences** compared with a competitive market (which would produce Qc where P = MC):\n\n"
  "- **Higher price, lower output**; **P > MC**, so **allocative inefficiency** and a **welfare loss**: units between Qm and Qc are worth more to consumers than they cost to make, but are not produced.\n"
  "- Usually **not productively efficient** (not at minimum ATC).\n"
  "- Consumer surplus is transferred to the firm as profit.\n\n"
  "**Possible benefits**: economies of scale can mean lower costs; abnormal profit can fund **research and development** and innovation (the argument for patents).\n\n"
  "A **natural monopoly** exists when economies of scale are so large that one firm can supply the whole market at a lower average cost than two or more firms (electricity grids, water pipes, railways). Competition would duplicate expensive networks, so governments usually regulate or own them. In Kazakhstan, KEGOC (electricity grid) and Kazakhstan Temir Zholy (railway network) are examples of state-owned network monopolies."},
 {"id": "monoarea", "title": "Profit, consumer surplus and welfare loss under monopoly", "body": "Practise reading this diagram: the blue rectangle is profit, the triangle above Pm is the remaining consumer surplus, and the area between Qm and Qc, between demand and MC, is the welfare loss.", "diagrams": [mono_area]},
 {"id": "olig", "title": "Oligopoly and game theory", "body":
  "In an oligopoly a few firms are **interdependent**: each must guess how rivals will react. The **concentration ratio** measures market power: a **4-firm concentration ratio** (CR4) is the combined market share of the four largest firms (above about 60–80% is usually read as a concentrated, oligopolistic market).\n\n"
  "**Collusive oligopoly**: firms agree (openly in a **cartel**, or tacitly) to fix prices or output and act like a monopoly. Cartels are illegal in most countries, including under Kazakhstan's competition law, and are investigated by the competition agency. OPEC is a cartel of oil-exporting countries; Kazakhstan participates in the wider **OPEC+** output agreements.\n\n"
  "**Non-collusive oligopoly**: firms compete, but often avoid price wars (price cuts are matched by rivals, so nobody gains) and use **non-price competition**: advertising, branding, quality, loyalty schemes.\n\n"
  "**Game theory** explains this. In the classic **prisoner's dilemma** each firm chooses 'high price' or 'low price'. If both keep prices high, both earn good profits; but each has an incentive to cut its price to win customers. If both cut, both are worse off. Without a binding agreement, the likely outcome is both cutting, even though cooperation would be better for them. This shows why collusion is tempting, and why cartels are unstable (members have an incentive to cheat)."},
 {"id": "monocomp", "title": "Monopolistic competition", "body":
  "Many firms sell **differentiated products**, so each faces a downward-sloping (fairly elastic) demand curve and has some control over price. In the short run a firm can earn abnormal profit, but **free entry** brings new rivals that take customers, shifting each firm's demand left until it just touches ATC: **only normal profit in the long run**.\n\n"
  "Firms are neither allocatively (P > MC) nor productively (not at minimum ATC) efficient, but consumers gain **variety** and choice.",
  "diagrams": [mc_lr]},
 {"id": "gov", "title": "Government responses to market power", "body":
  "- **Competition (anti-monopoly) law**: banning cartels and abuse of a dominant position; **fines**; blocking or setting conditions on **mergers**. In Kazakhstan this is the job of the Agency for Protection and Development of Competition.\n"
  "- **Regulation** of natural monopolies: price caps or regulated tariffs (Kazakhstan regulates utility tariffs for natural monopolies), quality standards.\n"
  "- **Nationalisation** (state ownership) or, the reverse, **privatisation** with regulation.\n"
  "- **Trade liberalisation**: lowering tariffs to let foreign competitors in.\n"
  "- **Breaking up** a monopoly into competing firms.\n\n"
  "**Evaluation**: regulators may lack information about firms' true costs; firms may 'capture' the regulator; price caps can reduce incentives to invest; fines must be large enough to deter. Breaking up a natural monopoly can raise costs."},
]
t211 = [
 {"term": "Market power", "def": "A firm's ability to influence the price of its product, raising it above marginal cost without losing all its customers."},
 {"term": "Perfect competition", "def": "A market with very many small firms selling identical products, free entry and exit and perfect information; firms are price takers."},
 {"term": "Monopoly", "def": "A market with a single seller of a product with no close substitutes, protected by high barriers to entry."},
 {"term": "Oligopoly", "def": "A market dominated by a few large, interdependent firms, with high barriers to entry."},
 {"term": "Monopolistic competition", "def": "A market with many firms selling differentiated products, with free entry and exit."},
 {"term": "Barriers to entry", "def": "Obstacles that prevent new firms from entering a market, such as economies of scale, legal barriers and brand loyalty."},
 {"term": "Economies of scale", "def": "Falling long-run average costs as a firm increases its scale of production."},
 {"term": "Natural monopoly", "def": "A market where one firm can supply the entire market at a lower average cost than two or more firms could, because of very large economies of scale."},
 {"term": "Marginal cost", "def": "The additional cost of producing one more unit of output."},
 {"term": "Marginal revenue", "def": "The additional revenue from selling one more unit of output."},
 {"term": "Normal profit", "def": "The minimum return needed to keep a firm in its industry; economic profit of zero."},
 {"term": "Abnormal profit", "def": "Profit above normal profit: total revenue greater than total (economic) cost."},
 {"term": "Profit maximisation", "def": "Producing the output where marginal cost equals marginal revenue."},
 {"term": "Allocative efficiency", "def": "Producing the combination of goods society values most, where price (marginal benefit) equals marginal cost."},
 {"term": "Productive efficiency", "def": "Producing at the lowest possible average cost (minimum ATC)."},
 {"term": "Concentration ratio", "def": "The combined market share of the largest firms in an industry, e.g. the four-firm concentration ratio."},
 {"term": "Collusion", "def": "An agreement between firms to limit competition, for example by fixing prices or sharing out the market."},
 {"term": "Cartel", "def": "A formal collusive agreement between firms or countries to restrict output and raise prices."},
 {"term": "Game theory", "def": "The study of strategic decision-making where each player's outcome depends on the choices of others."},
 {"term": "Non-price competition", "def": "Competition through advertising, branding, quality, service and product features rather than price."},
]
i211 = [
 classify("E-2.11-01", "Which market structure fits best?", [("pc", "Perfect competition"), ("mc", "Monopolistic competition"), ("ol", "Oligopoly"), ("mo", "Monopoly")], [
   ("Thousands of wheat farmers selling an identical crop at the world price", "pc", "Homogeneous product, price takers."),
   ("Hundreds of cafés in Almaty, each with its own style", "mc", "Many firms, differentiated products, easy entry."),
   ("Three mobile network operators holding nearly the whole market", "ol", "Few large interdependent firms, high entry costs."),
   ("The only company allowed to run the national electricity grid", "mo", "Single seller, legal and natural barriers."),
   ("Hairdressers in a city", "mc", "Many small firms, differentiated by skill and location."),
   ("Two aircraft makers supplying most of the world's large passenger jets", "ol", "A duopoly is an oligopoly with two firms.")]),
 mcq("E-2.11-02", "A profit-maximising firm produces where:", [
   ("Marginal cost equals marginal revenue", True, "Below that output, each extra unit adds more to revenue than to cost."),
   ("Average cost is lowest", False, "That is productive efficiency, not profit maximisation."),
   ("Total revenue is highest", False, "That is revenue maximisation (MR = 0)."),
   ("Price equals average cost", False, "That gives only normal profit.")]),
 numeric("E-2.11-03", "A firm sells {q} units at ${p} each. Its total costs are ${tc}. Calculate its economic profit.",
   {"q": [100, 500, 50], "p": [10, 30, 2], "m": [-20, 30, 5]}, derive={"tc": "q*p*(1 - m/100)"}, answer="q*p - q*p*(1 - m/100)", tol={"abs": 0.6}, unit="$",
   solution="TR = {q} × {p} = ${=q*p}. Profit = TR − TC = {=q*p} − {=tc} = **${=q*p - tc}**. A negative answer is a loss."),
 area("E-2.11-04", "Click the area that shows the monopolist's **abnormal profit**.", mono_area, ["PR"],
   "Profit = (price − average cost) × quantity: the rectangle between Pm and ATC at Qm."),
 area("E-2.11-05", "Click the **welfare loss** caused by monopoly.", mono_area, ["WL"],
   "The units between Qm and Qc are valued by consumers (demand) above their marginal cost but are not produced."),
 mcq("E-2.11-06", "Why does a monopolist's MR curve lie below its demand (AR) curve?", [
   ("To sell an extra unit it must lower the price on all the units it sells", True, "So the extra revenue from one more unit is less than its price."),
   ("Because its costs are higher than a competitive firm's", False, "MR is about revenue, not cost."),
   ("Because the government taxes monopoly profit", False, "Not related."),
   ("It doesn't: MR = AR for a monopolist", False, "That is true only for a price taker in perfect competition.")]),
 mcq("E-2.11-07", "In perfect competition, abnormal profits disappear in the long run because:", [
   ("New firms enter, market supply rises and the price falls to minimum ATC", True, "Free entry competes the profit away."),
   ("The government taxes them away", False, "No intervention is needed."),
   ("Firms raise their prices", False, "Firms are price takers."),
   ("Demand always falls in the long run", False, "Entry, not demand, is the mechanism.")]),
 multi("E-2.11-08", "Which are barriers to entry? Choose all that apply.", [
   ("Economies of scale enjoyed by existing large firms", True, "A new small firm would have higher average costs."),
   ("Patents and government licences", True, "Legal barriers."),
   ("Many small firms selling identical products", False, "That describes free entry in perfect competition."),
   ("Strong brand loyalty built by heavy advertising", True, "Newcomers must spend heavily to win customers."),
   ("Control of an essential network such as pipelines", True, "Rivals cannot reach customers without it.")]),
 numeric("E-2.11-09", "The sales of the four largest firms in an industry are ${a}m, ${b}m, ${c}m and ${d}m. Total industry sales are ${t}m. Calculate the four-firm concentration ratio (%).",
   {"a": [60, 120, 10], "b": [40, 80, 10], "c": [20, 50, 5], "d": [10, 30, 5], "x": [40, 200, 20]}, derive={"t": "a+b+c+d+x"}, answer="(a+b+c+d)/(a+b+c+d+x)*100", tol={"abs": 0.11}, unit="%", dp=1,
   solution="CR4 = (sum of the four firms' sales ÷ total sales) × 100 = ({=a+b+c+d} ÷ {=t}) × 100 = **{=(a+b+c+d)/t*100|1}%**. A high ratio suggests an oligopoly."),
 mcq("E-2.11-10", "Two firms each choose a high or low price. If both choose high, each earns $10m. If one cuts while the other stays high, the cutter earns $14m and the other $4m. If both cut, each earns $6m. Without collusion, what is the likely outcome?", [
   ("Both cut their price and earn $6m each", True, "Whatever the rival does, cutting pays more ($14m > $10m; $6m > $4m), so both cut: the prisoner's dilemma."),
   ("Both keep a high price and earn $10m each", False, "That is better for both, but each has an incentive to cheat without a binding agreement."),
   ("One cuts and one stays high", False, "The firm staying high would switch to cutting."),
   ("They cannot decide, so the outcome is random", False, "Each firm has a dominant strategy: cut.")]),
 mcq("E-2.11-11", "Why are cartels often unstable?", [
   ("Each member can gain by secretly producing more or charging less than agreed", True, "The incentive to cheat, as in the prisoner's dilemma."),
   ("Because they always make losses", False, "They usually raise profits."),
   ("Because demand is perfectly elastic", False, "No."),
   ("Because members have identical costs", False, "Different costs actually make agreement harder.")]),
 mcq("E-2.11-12", "Why might a government prefer to regulate a natural monopoly rather than break it up?", [
   ("Splitting it would lose economies of scale and duplicate costly networks, raising average costs", True, "One firm can supply the market most cheaply."),
   ("Natural monopolies never make abnormal profits", False, "They can, which is why they are regulated."),
   ("Breaking up firms is always illegal", False, "Competition law can order break-ups."),
   ("Regulation has no costs", False, "Regulators need information and can be captured.")]),
 classify("E-2.11-13", "Efficiency in the long run: is each statement true or false?", [("t", "True"), ("f", "False")], [
   ("A perfectly competitive firm is allocatively efficient (P = MC)", "t", ""), ("A monopolist sets P = MC", "f", "It sets MC = MR, with P above MC."),
   ("A monopolistically competitive firm earns only normal profit in the long run", "t", "Free entry."), ("A monopolistically competitive firm produces at minimum ATC", "f", "Its downward-sloping demand touches ATC to the left of the minimum."),
   ("A perfectly competitive firm produces at minimum ATC", "t", "Productive efficiency.")]),
]
e211 = [
 exam_written("E-2.11-P1a", "P1", "p1a", 10, "Paper 1 (a): why monopoly is a market failure",
   "Explain why a monopoly may lead to a misallocation of resources. [10]",
   ["monopoly", "barriers to entry", "marginal revenue|MR", "marginal cost|MC", "profit maximis", "allocative efficiency|allocatively", "welfare loss|deadweight", "price|output"],
   [check("def", "I define monopoly and name barriers to entry."), check("diag", "My diagram shows D = AR, MR, MC (and ATC), Qm where MC = MR, Pm from demand, Qc where P = MC, and the welfare loss."),
    check("chain", "I explain why output is restricted and price raised (MR below AR, MC = MR)."),
    check("ae", "I explain allocative inefficiency: P > MC, units valued above cost not produced, welfare loss."),
    check("lr", "I explain why abnormal profit persists (barriers to entry).")],
   "A **monopoly** is a market with a single seller of a product with no close substitutes, protected by high **barriers to entry** such as economies of scale, patents or control of a network.\n\n"
   "Because it is the only seller, the monopolist faces the downward-sloping market demand curve (D = AR). To sell an extra unit it must lower the price on all units, so **marginal revenue (MR) lies below AR**. A profit-maximising monopolist produces where **MC = MR**, at Qm in the diagram, and charges the highest price consumers will pay for that output, Pm, read from the demand curve. Price is above average cost, so it earns **abnormal profit**, and barriers to entry stop rivals from competing it away in the long run.\n\n"
   "A competitive market would produce where price equals marginal cost, at Qc, with a lower price. Society's resources are allocated efficiently when the value of the last unit to consumers (shown by price) equals the cost of producing it (MC). Under monopoly, at Qm price is **above** MC: consumers value additional units more than they cost to produce, yet these units between Qm and Qc are not produced. The monopolist therefore **under-allocates** resources to this good, and the area between the demand curve and MC from Qm to Qc is a **welfare loss** to society.\n\n"
   "In addition, part of the consumer surplus that would exist at the competitive price is transferred to the firm as profit, and the monopolist is unlikely to produce at minimum average cost, so it is usually not productively efficient either. For these reasons monopoly is a form of market failure.",
   diagram=True, defineTerm="monopoly", hl=True),
 exam_written("E-2.11-P1b", "P1", "p1b", 15, "Paper 1 (b): regulating market power",
   "Using real-world examples, evaluate the effectiveness of government policies to reduce the market power of firms. [15]",
   ["competition law|anti-monopoly|antitrust", "regulation|price cap", "fines|fine", "merger", "nationalis", "natural monopoly", "economies of scale", "welfare loss|allocative", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define market power."), check("diag", "I use a monopoly diagram (welfare loss) and show how a policy changes the outcome."),
    check("pol", "I explain at least two policies (e.g. competition law and fines, price regulation, trade liberalisation, nationalisation)."),
    check("ex", "I use a real example with detail (e.g. Kazakhstan's competition agency, utility tariff regulation, an EU fine)."),
    check("eval", "I evaluate: information problems, regulatory capture, loss of economies of scale, incentives to innovate, short vs long run."),
    check("judge", "I reach a justified conclusion about which policy works best in which situation.")],
   "**Market power** is a firm's ability to raise its price above marginal cost without losing all its customers. A monopolist restricts output to where MC = MR and charges a price above MC, creating a welfare loss. Governments use several policies to reduce this power.\n\n"
   "**Competition law and fines.** Most countries ban cartels and the abuse of a dominant position and can block mergers. In Kazakhstan, the Agency for Protection and Development of Competition investigates price-fixing and can impose fines. Where it works, the threat of fines deters collusion and keeps prices closer to competitive levels. However, cartels are secret and hard to prove, investigations take years, and fines are effective only if they are large compared with the profits gained. [In a real answer, give one specific, verified case with its figures.]\n\n"
   "**Price regulation of natural monopolies.** Where one firm can supply the whole market most cheaply, as with electricity grids or water networks, breaking it up would duplicate infrastructure and lose economies of scale. Instead the government sets a maximum tariff. In the monopoly diagram, a price cap set near the point where demand meets MC removes the incentive to restrict output, moving output towards the allocatively efficient level. Kazakhstan regulates tariffs for natural monopolies in this way. The difficulty is information: the regulator does not know the firm's true costs, and firms have an incentive to exaggerate them. Caps set too low reduce investment and quality, while caps set too high leave profits untouched. Regulators may also be 'captured' by the industry.\n\n"
   "**Trade liberalisation and lower barriers to entry.** Removing tariffs or licensing barriers exposes domestic firms to competition, lowering prices without the need for detailed regulation. This works for traded goods but not for local network monopolies, and foreign rivals may themselves be large firms.\n\n"
   "**Nationalisation** gives the state direct control of prices and output, but state firms may lack incentives to cut costs or innovate.\n\n"
   "Finally, some market power has benefits: abnormal profit can fund research and development, which is why patents deliberately create temporary monopolies.\n\n"
   "**In conclusion**, no single policy is effective everywhere. For natural monopolies, regulation is more effective than break-up, provided the regulator is independent and well informed. For other industries, strong competition law with large fines, combined with lower barriers to entry, is usually the most effective way to reduce market power, though its success depends on enforcement capacity.",
   diagram=True, defineTerm="market power", hl=True),
]

# ---------- 2.12 equity
n212 = [
 {"id": "why", "title": "Why free markets do not deliver equity", "body":
  "Markets allocate goods to those **willing and able to pay**. Incomes come from the **factors of production** people own: wages from labour, rent from land, interest from capital and profit from enterprise. Because ownership of these factors is very unequal (education, skills, inherited wealth, property), market incomes are unequal too.\n\n"
  "**Equity** means fairness; it is not the same as equality. Free markets can be **efficient** and still produce outcomes that many people consider **unfair**: some households cannot afford education, healthcare or housing, while others hold most of the wealth. This is why the inability to achieve equity is treated as a **market failure** in the IB course.\n\n"
  "Inequality can also reinforce itself: children from low-income households have less access to good education and health care, so they earn less as adults (low **intergenerational mobility**)."},
 {"id": "links", "title": "What governments do (links to 3.4)", "body":
  "- **Progressive taxation** and **transfer payments** (pensions, child benefits, targeted social assistance in Kazakhstan).\n"
  "- **Direct provision** of merit goods such as education and healthcare, free or subsidised.\n"
  "- **Minimum wages** and labour-market policies.\n"
  "- These policies have **opportunity costs** and may affect incentives to work and invest; the debate is about the balance between **equity and efficiency**. Unit 3.4 studies measures of inequality (Lorenz curve, Gini coefficient) and policies in detail."},
]
t212 = [
 {"term": "Equity", "def": "Fairness in the distribution of income, wealth and opportunities; not the same as equality."},
 {"term": "Equality", "def": "A state in which everyone has the same income, wealth or opportunities."},
 {"term": "Factor incomes", "def": "Incomes earned from owning factors of production: wages, rent, interest and profit."},
 {"term": "Transfer payments", "def": "Payments from the government to individuals, such as pensions or unemployment benefits, with no good or service given in return."},
]
i212 = [
 mcq("E-2.12-01", "Why do free markets tend to produce unequal incomes?", [
   ("Incomes depend on the factors of production people own, and ownership is unequal", True, "Skills, education, land and capital are unequally distributed."),
   ("Because markets are always inefficient", False, "Markets can be efficient and still unequal."),
   ("Because prices are set by the government", False, "In free markets they are not."),
   ("Because everyone earns the same wage", False, "No.")]),
 classify("E-2.12-02", "Equity or equality?", [("eq", "Equity (fairness)"), ("el", "Equality (the same for everyone)")], [
   ("Every household receives exactly the same income", "el", ""), ("Children from all backgrounds have a fair chance of a good education", "eq", ""),
   ("Higher-income earners pay a larger share of their income in tax", "eq", "A judgement about fairness."), ("Everyone owns the same amount of wealth", "el", "")]),
 mcq("E-2.12-03", "Which is an example of a government policy to make market outcomes more equitable?", [
   ("Free public education funded by progressive taxes", True, "It gives opportunities regardless of income."),
   ("Removing all taxes on high incomes", False, "That would increase inequality."),
   ("Abolishing pensions", False, "Pensions are transfers that reduce poverty in old age."),
   ("Letting the market decide who receives healthcare", False, "That is the outcome policy tries to change.")]),
]
e212 = [
 exam_written("E-2.12-SQ", "P1", "short", 4, "Short answer: equity and the market",
   "Explain why the market's inability to achieve equity is considered a market failure. [4]",
   ["equity", "factors of production|factor", "income", "willing and able|ability to pay", "unequal|inequality"],
   [check("def", "I define equity (fairness, not equality)."), check("mech", "I explain that market incomes depend on factor ownership, which is unequal."),
    check("fail", "I explain why the result can be judged unfair even if efficient.")],
   "**Equity** means fairness in how income and opportunities are distributed. In a free market, goods go to those willing and able to pay, and people's incomes depend on the factors of production they own. Because skills, education, land and capital are distributed very unequally, market incomes are unequal, and low-income households may be unable to afford essentials such as healthcare or education. Even if the market allocates resources efficiently, this distribution may be judged unfair, so it is treated as a market failure that may justify intervention."),
]

save({"id": "E-2.11", "intro": "HL: how the number of firms and barriers to entry shape prices, output and efficiency, from perfect competition to monopoly, with game theory and government responses.",
      "misconception": {"wrong": "A monopolist can charge any price it likes.", "right": "A monopolist is limited by demand: it chooses output where MC = MR and the highest price consumers will pay for that output. A higher price means selling less."},
      "notes": n211, "keyTerms": t211, "items": i211, "exam": e211})
save({"id": "E-2.12", "intro": "Why markets, even efficient ones, can produce outcomes that are not fair, and what governments can do about it.",
      "misconception": {"wrong": "Equity means everyone should have the same income.", "right": "Equity means fairness. A fair distribution may still be unequal; the debate is about how much inequality is acceptable and how to reduce unfair inequality of opportunity."},
      "notes": n212, "keyTerms": t212, "items": i212, "exam": e212})
print(round(q_min,2), round(p_lr,2), round(q_sr,2), round(c_sr,2), round(q_m,2), round(p_m,2), round(c_m,2), round(q_c,2), round(p_c,2))
