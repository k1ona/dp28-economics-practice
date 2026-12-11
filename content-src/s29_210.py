import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

# ---------------- 2.9 Public goods
notes29 = [
 {"id": "what", "title": "What are public goods?", "body":
  "Goods can be classified by two features:\n\n"
  "- **Rivalry**: one person's consumption reduces the amount available to others.\n"
  "- **Excludability**: it is possible to prevent people who do not pay from consuming it.\n\n"
  "**Private goods** (a sandwich, a phone) are rivalrous and excludable. **Public goods** are **non-rivalrous** and **non-excludable**: street lighting, national defence, lighthouses, flood barriers, public fireworks. **Common pool resources** (2.8) are rivalrous but non-excludable."},
 {"id": "free", "title": "The free rider problem", "body":
  "Because no one can be excluded from a public good, people can benefit without paying: they **free ride**. Private firms cannot charge enough to cover their costs, so they do not produce the good at all, even though society values it highly. This is the most extreme form of market failure: a **missing market**, with zero output where the optimum is positive.\n\n"
  "Note the difference from merit goods: a merit good (education) is underprovided by the market; a pure public good is not provided at all."},
 {"id": "gov", "title": "Government responses", "body":
  "- **Direct provision** financed by taxes: governments provide defence, street lighting and flood defences themselves.\n"
  "- **Contracting out**: the government pays private firms to provide the good (for example a private company builds and maintains street lights under a government contract), keeping the finance public but using private efficiency.\n\n"
  "**Evaluation**: tax financing has an opportunity cost; it is hard to know how much people value a public good, because they have no reason to reveal their true preferences; contracting out can lower costs but needs careful contracts and monitoring of quality."},
 {"id": "quasi", "title": "Quasi-public goods and technology", "body":
  "Many goods are only partly public. A road is non-excludable when empty but becomes rivalrous when congested, and tolls can make it excludable. Technology changes classifications: encrypted TV signals made broadcasts excludable. Classifying a good is often a matter of degree, which is a good evaluation point."},
]
terms29 = [
 {"term": "Public good", "def": "A good that is non-rivalrous and non-excludable, such as national defence or street lighting."},
 {"term": "Non-rivalrous", "def": "One person's consumption does not reduce the amount available to others."},
 {"term": "Non-excludable", "def": "It is not possible to prevent people who do not pay from consuming the good."},
 {"term": "Free rider problem", "def": "People benefit from a good without paying for it, so private firms cannot cover their costs and do not provide it."},
 {"term": "Private good", "def": "A good that is rivalrous and excludable."},
 {"term": "Contracting out", "def": "The government pays private firms to provide a good or service that it finances."},
 {"term": "Quasi-public good", "def": "A good with some but not all features of a public good, such as a road that becomes congested."},
]
items29 = [
 classify("E-2.9-01", "Classify each good.", [("pub", "Public good"), ("priv", "Private good"), ("cpr", "Common pool resource")], [
   ("National defence", "pub", "Non-rivalrous and non-excludable."),
   ("A bag of rice", "priv", "Rivalrous and excludable."),
   ("Fish in the open sea", "cpr", "Rivalrous but non-excludable."),
   ("A lighthouse", "pub", "Every ship benefits; no ship can be excluded."),
   ("A concert ticket", "priv", "Excludable (no ticket, no entry) and rivalrous (seats are limited)."),
   ("Groundwater pumped by farmers", "cpr", "Rivalrous and hard to exclude.")]),
 mcq("E-2.9-02", "Why will a free market not provide street lighting?", [
   ("Because people can benefit without paying, firms cannot collect enough revenue to cover costs", True, "Non-excludability creates the free rider problem."),
   ("Because street lighting has no benefits", False, "It has large benefits: safety, longer use of streets."),
   ("Because it is rivalrous", False, "It is non-rivalrous: one person's use does not reduce another's."),
   ("Because demand is price elastic", False, "Elasticity is not the problem.")]),
 mcq("E-2.9-03", "Which is the best description of 'non-rivalrous'?", [
   ("One more consumer does not reduce the amount available to others", True, "The marginal cost of one more user is zero."),
   ("No one can be stopped from consuming it", False, "That is non-excludable."),
   ("It is provided free by the government", False, "Provision is not the definition."),
   ("It has no close substitutes", False, "That relates to elasticity.")]),
 mcq("E-2.9-04", "A government pays a private company to build and run a flood barrier. This is an example of:", [
   ("Contracting out", True, "The government finances; a private firm provides."),
   ("Privatisation of a public good", False, "The government still pays and owns the decision."),
   ("A Pigouvian tax", False, "No tax is involved."),
   ("Market provision", False, "The market alone would not provide it.")]),
 multi("E-2.9-05", "Which are problems with government provision of public goods? Choose all that apply.", [
   ("It is hard to know how much people value the good", True, "People have no reason to reveal their true willingness to pay."),
   ("Tax finance has an opportunity cost", True, "Money spent here cannot be spent on schools or hospitals."),
   ("Firms will over-provide the good", False, "The problem is that the market provides none."),
   ("Government provision may be inefficient without competition", True, "One reason governments contract out.")]),
 mcq("E-2.9-06", "A toll road that is rarely congested is best described as:", [
   ("A quasi-public good made excludable by the toll", True, "Tolls allow exclusion; with little congestion it is close to non-rivalrous."),
   ("A pure public good", False, "The toll makes it excludable."),
   ("A common pool resource", False, "It is not rivalrous when uncongested and it is excludable."),
   ("A merit good", False, "Merit goods are defined by underconsumption, not by these features.")]),
]
exam29 = [
 {"id": "E-2.9-P1a", "paper": "P1", "kind": "p1a", "marks": 10, "minutes": 20, "minWords": 230, "diagram": False,
  "title": "Paper 1 (a): public goods",
  "prompt": "Explain why public goods are not provided by the free market. [10]",
  "keyTerms": ["public good", "non-rivalrous|non-rival", "non-excludable", "free rider|free-rider|free riding", "market failure", "missing market", "direct provision|government provision|contracting out"],
  "defineTerm": "public good",
  "checklist": [check("def", "I define public goods using both characteristics."),
                check("nr", "I explain non-rivalry with an example."),
                check("ne", "I explain non-excludability and the free rider problem."),
                check("mf", "I explain why firms cannot make a profit, so the market is missing (market failure).")],
  "model":
  "A **public good** is a good that is both **non-rivalrous** and **non-excludable**. Examples include national defence, street lighting and flood defences.\n\n"
  "A good is non-rivalrous when one person's consumption does not reduce the amount available to others: when one more person walks down a lit street, the light available to everyone else is unchanged. A good is non-excludable when it is impossible, or too costly, to stop people who have not paid from benefiting: a flood barrier protects every house behind it, whether or not the owner has paid.\n\n"
  "Non-excludability creates the **free rider problem**. Because people know they will benefit whether or not they pay, each has an incentive to let others pay and to enjoy the good for free. If a private firm tried to sell flood protection, few households would pay, so the firm could not raise enough revenue to cover its costs. Since firms in a free market produce only what they can sell at a profit, they will not supply the good at all.\n\n"
  "Non-rivalry adds to the problem: since an extra user costs nothing, there is no efficient reason to exclude anyone, so charging would not be desirable even if it were possible.\n\n"
  "The result is a **missing market**: zero output, even though the good has a large social benefit and the socially optimal quantity is well above zero. This is an extreme case of **market failure**, which is why governments usually provide public goods directly, financed by taxation, or contract out their provision to private firms."},
]

# ---------------- 2.10 Asymmetric information (HL)
ai_diag = {"w": 10, "h": 10, "xLabel": "Quantity", "yLabel": "Price", "title": "Asymmetric information: buyers' uncertainty lowers demand below the full-information level",
  "lines": [{"id": "D", "label": "D = MSB (full info)", "color": "d", "pts": [[0, 9], [11.25, 0]]},
            {"id": "D2", "label": "D (asym. info)", "color": "d", "dash": True, "pts": [[0, 7.4], [9.25, 0]]},
            {"id": "S", "label": "S", "color": "s", "pts": [[0, 1], [12, 10.6]]}],
  "points": [{"x": 5, "y": 5, "xTick": "Q*"}, {"x": 4, "y": 4.2, "xTick": "Qai"}],
  "regions": [{"id": "WL", "pts": [[4, 5.8], [4, 4.2], [5, 5]], "shade": True, "fill": "b", "tag": "WL"}],
  "alt": "Demand under asymmetric information lies below full-information demand; quantity Qai below Q*"}
notes210 = [
 {"id": "what", "title": "Asymmetric information", "body":
  "**Asymmetric information** exists when buyers and sellers do not have equal access to information about a good or service. The side with less information makes choices it would not make with full information, so the market misallocates resources: usually an **underallocation**.",
  "diagrams": [ai_diag],
  "after": "One common way to show it: cautious buyers who cannot judge quality are willing to pay less, so demand lies below the full-information demand (MSB), and the quantity traded Qai is below the optimum Q*. **Exception**: if buyers do not know about a hidden danger (unsafe food or toys), they may buy *too much*, an overallocation."},
 {"id": "adverse", "title": "Adverse selection", "body":
  "**Adverse selection** happens when one party has better information about the **quality or type** of what is traded **before** the deal.\n\n"
  "- **Seller knows more**: used-car markets. Buyers cannot tell good cars from bad ones ('lemons'), so they offer an average price. Owners of good cars will not sell at that price and leave the market, so average quality falls, buyers offer less, and the market shrinks.\n"
  "- **Buyer knows more**: health insurance. People who know they are likely to be ill are most keen to buy insurance. Insurers raise premiums to cover them; healthy people drop out; premiums rise again. Insurance is underprovided and some people cannot get cover.\n\n"
  "Professionals such as doctors may also use their superior information to sell more treatment than is needed: **supplier-induced demand**."},
 {"id": "moral", "title": "Moral hazard", "body":
  "**Moral hazard** happens **after** a deal: one party changes its behaviour and takes more risks because someone else bears the cost. A driver with full insurance may drive less carefully; a bank that expects to be rescued by the government may make riskier loans (part of the story of the 2008 financial crisis).\n\n"
  "It is not about ethics: the term means the behaviour changes because the risk is no longer carried by the person taking it.\n\n"
  "**Adverse selection = hidden type, before the deal. Moral hazard = hidden action, after the deal.**"},
 {"id": "gov", "title": "Government responses", "body":
  "- **Legislation and regulation**: disclosure rules, consumer-protection laws, safety standards, financial regulation (after 2008, higher capital requirements for banks).\n"
  "- **Provision of information**: food labels, quality ratings, public data on schools or hospitals.\n"
  "- **Licensing**: doctors, lawyers and pharmacists must be licensed, which protects buyers but can restrict supply and raise prices.\n"
  "- **Compulsory insurance** or public provision: making insurance compulsory for everyone stops healthy people leaving the pool.\n\n"
  "Evaluation: regulation is costly to design and enforce and may lag behind markets; information only helps if consumers read and understand it; licensing can protect existing professionals from competition.",
  "example": {"title": "Kazakhstan: compulsory insurance", "body": "Kazakhstan's 2015 law on compulsory social medical insurance requires people who return to the system after a gap to pay back missed contributions (up to 12 months) to regain cover, which limits joining only when ill, a response to adverse selection. The compulsory motor-liability insurance law sets premiums with a bonus-malus coefficient based on a driver's at-fault claims, which makes careless drivers pay more, a response to moral hazard.", "source": "Law No. 405-V of 16 November 2015, Art. 5; Law No. 446 of 1 July 2003, Arts. 1 and 19 (adilet.zan.kz)"}},
 {"id": "priv", "title": "Private responses", "body":
  "- **Signalling** (by the side with more information): warranties, guarantees, brand names, service records, qualifications. A seller of a good car can offer a warranty that a seller of a bad car could not afford.\n"
  "- **Screening** (by the side with less information): insurers use medical checks and questionnaires; buyers read reviews and ratings; employers test applicants.\n"
  "- **Deductibles (excesses) and co-payments**: the insured pays the first part of any claim, so they keep an incentive to be careful (against moral hazard) and risky people self-select into different policies.\n\n"
  "Evaluation: signals can be misleading; screening can exclude people with health conditions; deductibles fall hardest on low-income households, an **equity** concern."},
]
terms210 = [
 {"term": "Asymmetric information", "def": "A situation in which buyers and sellers do not have equal access to information about a good or service."},
 {"term": "Adverse selection", "def": "Before a transaction, one party has more information about the quality or risk of what is traded, so the less-informed party's choices drive good quality or low-risk participants out of the market."},
 {"term": "Moral hazard", "def": "After a transaction, one party takes more risks because the costs of those risks are borne by another party."},
 {"term": "Signalling", "def": "Action by the better-informed party to reveal information, such as warranties or qualifications."},
 {"term": "Screening", "def": "Action by the less-informed party to obtain information, such as medical checks by an insurer."},
 {"term": "Supplier-induced demand", "def": "Sellers with more information, such as doctors, persuade buyers to purchase more than they need."},
 {"term": "Licensing", "def": "A legal requirement to hold a licence before working in an occupation or selling a product, to protect buyers."},
 {"term": "Deductible", "def": "The part of an insurance claim the insured person must pay themselves, which keeps an incentive to avoid risk."},
]
items210 = [
 classify("E-2.10-01", "Adverse selection or moral hazard?", [("as", "Adverse selection"), ("mh", "Moral hazard")], [
   ("After buying phone insurance, a student stops using a protective case", "mh", "Behaviour changes after the deal because the insurer bears the cost."),
   ("People with health problems are the most eager to buy health insurance", "as", "Hidden information about risk, before the deal."),
   ("A seller hides the fact that a used car has been in a flood", "as", "Hidden quality before the sale."),
   ("A bank makes riskier loans because it expects a government rescue", "mh", "Risk-taking after the guarantee, because others bear the cost."),
   ("Only the riskiest drivers choose a policy with no excess", "as", "Self-selection by hidden type."),
   ("A worker paid a fixed salary with no checks takes long breaks", "mh", "A hidden action after the contract (the principal cannot observe effort).")], hl=True),
 mcq("E-2.10-02", "In the used-car market, why can asymmetric information make good cars disappear from the market?", [
   ("Buyers offer only an average price, so owners of good cars refuse to sell", True, "Good cars leave, average quality falls, and the price buyers offer falls further."),
   ("Because good cars are always more expensive to produce", False, "Production costs are not the issue."),
   ("Because sellers know less than buyers", False, "Here sellers know more."),
   ("Because the government bans used-car sales", False, "No intervention is involved.")], hl=True),
 mcq("E-2.10-03", "A car dealer offers a two-year warranty on every used car. This is an example of:", [
   ("Signalling by the better-informed party", True, "Only a seller confident in quality can afford the warranty."),
   ("Screening by the less-informed party", False, "Screening is done by the buyer."),
   ("Moral hazard", False, "Moral hazard is about behaviour after a deal."),
   ("Licensing", False, "Licensing is a government requirement.")], hl=True),
 mcq("E-2.10-04", "Which is the best way to tell adverse selection from moral hazard?", [
   ("Adverse selection is about hidden information before the deal; moral hazard is about hidden actions after it", True, "Hidden type vs hidden action."),
   ("Moral hazard always involves dishonest behaviour", False, "It is about incentives, not morality."),
   ("Adverse selection happens only in insurance", False, "It happens in used cars, labour markets, food quality and more."),
   ("They are two names for the same thing", False, "They differ in timing and cause.")], hl=True),
 match("E-2.10-05", "Match each response to the problem it mainly addresses.", [
   ("An insurance excess (deductible)", "Careless behaviour after buying insurance"),
   ("A medical check before insurance is sold", "Insurer cannot see the buyer's health risk"),
   ("Licensing of doctors", "Patients cannot judge a doctor's competence"),
   ("Compulsory health insurance for everyone", "Healthy people leaving the insurance pool"),
   ("Calorie labels on food", "Consumers lack information about what they eat")], hl=True),
 multi("E-2.10-06", "Which are limitations of government responses to asymmetric information? Choose all that apply.", [
   ("Regulation is costly to enforce and may lag behind new products", True, "Monitoring has an opportunity cost."),
   ("Licensing can restrict supply and raise prices", True, "It can protect existing professionals from competition."),
   ("Information is only useful if consumers read and understand it", True, "Labels can be ignored."),
   ("They always remove the market failure completely", False, "They reduce it at a cost.")], hl=True),
 mcq("E-2.10-07", "Without any intervention, asymmetric information in a market usually leads to:", [
   ("Underallocation of resources compared with the full-information optimum", True, "Cautious buyers (or insurers) trade less than they would with full information."),
   ("Exactly the optimal quantity", False, "Choices are distorted by missing information."),
   ("Overallocation in every case", False, "Overallocation happens when buyers are unaware of hidden dangers, but usually trade falls."),
   ("Higher producer surplus for all firms", False, "High-quality firms may be driven out.")], hl=True),
]
exam210 = [
 {"id": "E-2.10-P1a", "paper": "P1", "hl": True, "kind": "p1a", "marks": 10, "minutes": 20, "minWords": 250, "diagram": False,
  "title": "Paper 1 (a) HL: responding to asymmetric information",
  "prompt": "Explain two ways in which a government might respond to asymmetric information in a market. [10]",
  "keyTerms": ["asymmetric information", "adverse selection", "moral hazard", "regulation|legislation", "licensing|licence|license", "information|labelling|disclosure", "market failure|underallocation|allocative"],
  "defineTerm": "asymmetric information",
  "checklist": [check("def", "I define asymmetric information (and adverse selection / moral hazard where I use them)."),
                check("two", "I explain two distinct government responses, each with an example."),
                check("how", "For each, I explain how it reduces the information gap or changes incentives."),
                check("af", "I link back to the market failure: trade moves closer to the full-information quantity.")],
  "model":
  "**Asymmetric information** exists when buyers and sellers do not have equal access to information about a good or service. It can lead to **adverse selection**, where one party knows more about quality or risk before the deal, and to **moral hazard**, where a party takes more risks after a deal because someone else bears the cost. In both cases the market fails to allocate resources efficiently, usually trading less than it would with full information.\n\n"
  "One response is **legislation that requires the provision of information**. Food producers can be required to print ingredients and nutrition values, and sellers of used cars can be required to disclose the car's accident and service history. This narrows the information gap: buyers can judge quality, so they are willing to pay a price that matches it. Sellers of high-quality goods no longer leave the market, and the quantity traded moves towards the full-information level.\n\n"
  "A second response is **licensing**. Doctors, pharmacists and lawyers must hold a licence, which they receive only after meeting standards of training and conduct. Patients cannot judge a doctor's competence themselves, so the licence acts as a guarantee of minimum quality. This protects buyers from low-quality providers and increases trust, and so demand, in the market. However, licensing can restrict the number of providers, raising prices.\n\n"
  "Governments can also address insurance markets by making insurance **compulsory**, so that low-risk people cannot leave the pool, which limits adverse selection. Each of these responses reduces the gap between what buyers and sellers know and so moves the market closer to allocative efficiency."},
 {"id": "E-2.10-P1b", "paper": "P1", "hl": True, "kind": "p1b", "marks": 15, "minutes": 30, "minWords": 450, "diagram": True,
  "title": "Paper 1 (b) HL: government vs private responses",
  "prompt": "Using real-world examples, evaluate the view that private responses are more effective than government intervention in dealing with asymmetric information. [15]",
  "keyTerms": ["asymmetric information", "adverse selection", "moral hazard", "signalling|signal", "screening|screen", "regulation|legislation|licensing", "deductible|excess", "equity|low-income"],
  "defineTerm": "asymmetric information",
  "checklist": [check("def", "I define asymmetric information, adverse selection and moral hazard."),
                check("diag", "I include and explain a diagram showing underallocation (Qai < Q*)."),
                check("priv", "I explain private responses (signalling, screening, deductibles) with examples."),
                check("gov", "I explain government responses (regulation, information, licensing, compulsory insurance) with examples."),
                check("ex", "I develop at least one real example (e.g. Kazakhstan's compulsory medical or motor insurance)."),
                check("eval", "I weigh cost, effectiveness, equity and when each works best."),
                check("judge", "I reach a supported judgement.")],
  "model":
  "**Asymmetric information** exists when one side of a market knows more than the other. It causes **adverse selection** (hidden information about quality or risk before a deal) and **moral hazard** (risky behaviour after a deal when someone else bears the cost). With cautious buyers or insurers, demand is lower than it would be with full information, so the quantity traded Qai is below the optimum Q*, as the diagram shows: a welfare loss.\n\n"
  "**Private responses** come from the market itself. Better-informed sellers **signal** quality: used-car dealers offer warranties, firms invest in brand reputations, and online platforms display seller ratings. Less-informed buyers **screen**: insurers use medical questionnaires and driving records. Insurers also use **deductibles** so that policyholders bear part of any loss and keep an incentive to take care, reducing moral hazard. These responses cost the government nothing and adapt quickly, which is a strong argument for them.\n\n"
  "However, private responses are incomplete. Signals can mislead (fake reviews), and screening can work against the people who need cover most: insurers that screen out people with health conditions solve their own adverse-selection problem by leaving the sick uninsured. Deductibles fall hardest on low-income households, raising **equity** concerns.\n\n"
  "**Government intervention** can address problems that the market cannot. Kazakhstan's compulsory social medical insurance makes people who rejoin after a gap pay up to 12 months of missed contributions, which stops people joining only when they become ill. Its compulsory motor-liability insurance uses a bonus-malus coefficient, so drivers with at-fault claims pay higher premiums, a direct response to moral hazard. Licensing of doctors and food-labelling laws protect consumers who could never judge quality themselves. The weaknesses are cost, slow adjustment to new products, and the risk that licensing restricts supply and raises prices.\n\n"
  "Which works better depends on the market. Where quality can be revealed cheaply and buyers make repeat purchases, private signals and reputations work well (consumer electronics, online retail). Where the consequences of poor information are severe, information is highly technical, or private screening excludes vulnerable groups (health care, finance), government action is needed. The most effective approach is often a combination: Kazakhstan's motor-insurance scheme uses a government mandate with a market-style price signal.\n\n"
  "On balance, the view is only partly valid: private responses are more efficient for everyday goods, but in markets where information gaps are large and equity matters, government intervention is more effective."},
]

save({"id": "E-2.9", "intro": "Why the free market does not provide goods that are non-rivalrous and non-excludable, and how governments respond.",
      "misconception": {"wrong": "A public good is anything the government provides, such as schools or hospitals.", "right": "A public good is defined by two features: non-rivalrous and non-excludable. Education is provided by governments but is excludable and rivalrous: it is a merit good."},
      "notes": notes29, "keyTerms": terms29, "items": items29, "exam": exam29})
for n in notes210: n["hl"] = True
for t in terms210: t["hl"] = True
save({"id": "E-2.10", "intro": "HL only. How unequal information between buyers and sellers causes market failure (adverse selection and moral hazard), and how governments and markets respond.",
      "misconception": {"wrong": "Moral hazard means behaving immorally or dishonestly.", "right": "Moral hazard is about incentives: someone takes more risk because another party bears the cost. It happens after a deal; adverse selection happens before it.", "hl": True},
      "notes": notes210, "keyTerms": terms210, "items": items210, "exam": exam210})
