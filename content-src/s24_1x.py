import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

# ---------------- 2.4 (HL)
n24 = [
 {"id": "rational", "title": "Rational consumer choice", "body":
  "Standard (neoclassical) theory assumes consumers are **rational**: they have **consistent preferences** (if they prefer A to B and B to C, they prefer A to C), they have **perfect information**, and they aim to **maximise utility** (satisfaction). Firms are assumed to maximise profit. These assumptions make demand and supply models simple and testable."},
 {"id": "limits", "title": "Why real people are not perfectly rational", "body":
  "**Behavioural economics** combines economics and psychology to study how people actually decide.\n\n"
  "- **Imperfect information**: people rarely know every price, quality and risk.\n"
  "- **Bounded rationality**: people have limited time and mental capacity, so they use shortcuts and settle for 'good enough'.\n"
  "- **Bounded self-control**: people know what is good for them but still overeat, under-save or procrastinate.\n"
  "- **Bounded selfishness**: people care about others and about fairness, giving to charity and rejecting unfair offers.\n\n"
  "**Biases (rules of thumb)**:\n\n"
  "- **Anchoring and framing**: the first number seen ('was 20,000 ₸, now 12,000 ₸') or the way a choice is presented ('90% fat-free' vs '10% fat') changes decisions.\n"
  "- **Availability**: judging likelihood by how easily examples come to mind (fear of flying after a crash in the news).\n"
  "- **Social conformity (herd behaviour)**: doing what others do.\n"
  "- **Status quo bias / inertia**: sticking with the default option."},
 {"id": "choice", "title": "Choice architecture and nudges", "body":
  "**Choice architecture** is the way options are presented. Governments and firms can design it to steer behaviour:\n\n"
  "- **Default choice**: automatic enrolment in pension schemes (people can opt out, but most do not).\n"
  "- **Restricted choice**: limiting options to make decisions easier (a small number of pension funds to choose from).\n"
  "- **Mandated choice**: people must make an active decision (for example, stating whether they want to be an organ donor when getting a driving licence).\n\n"
  "A **nudge** changes behaviour without banning options or significantly changing prices. Strengths: cheap, preserves freedom of choice. Limits: effects can be small or temporary; questions of who decides what is 'good'; firms also use nudges in their own interest."},
 {"id": "obj", "title": "Business objectives", "body":
  "Firms do not always maximise profit:\n\n"
  "- **Profit maximisation**: the standard assumption.\n"
  "- **Corporate social responsibility (CSR)**: acting ethically towards workers, communities and the environment, which may build reputation and long-run profit.\n"
  "- **Market share**: becoming the largest firm, for economies of scale and market power.\n"
  "- **Satisficing**: aiming for satisfactory rather than maximum results, often because managers and owners have different goals.\n"
  "- **Growth**: maximising size or revenue, sometimes to reduce risk or raise managers' status."},
]
for n in n24: n["hl"] = True
t24 = [
 {"term": "Rational consumer choice", "def": "The assumption that consumers have consistent preferences and full information and maximise utility.", "hl": True},
 {"term": "Behavioural economics", "def": "The study of how psychological, social and cognitive factors affect economic decisions.", "hl": True},
 {"term": "Bounded rationality", "def": "People are rational within the limits of the information, time and mental capacity they have.", "hl": True},
 {"term": "Bounded self-control", "def": "People lack the self-control to always act in their own long-run interest.", "hl": True},
 {"term": "Bounded selfishness", "def": "People care about others and fairness, not only about themselves.", "hl": True},
 {"term": "Anchoring", "def": "Relying too heavily on the first piece of information seen when making a decision.", "hl": True},
 {"term": "Choice architecture", "def": "The design of the way choices are presented, which influences decisions.", "hl": True},
 {"term": "Default choice", "def": "The option that applies automatically unless a person actively chooses otherwise.", "hl": True},
 {"term": "Satisficing", "def": "Aiming for a satisfactory outcome rather than the maximum.", "hl": True},
 {"term": "Corporate social responsibility", "def": "A firm's commitment to act ethically towards workers, society and the environment.", "hl": True},
]
i24 = [
 classify("E-2.4-01", "Which bias or limit is shown?", [("anc", "Anchoring"), ("frm", "Framing"), ("avl", "Availability"), ("sc", "Bounded self-control"), ("herd", "Social conformity")], [
   ("A shop shows 'Was 40,000 ₸, now 25,000 ₸', and shoppers feel 25,000 ₸ is cheap", "anc", "The first price seen becomes the reference."),
   ("Patients prefer a treatment with a '90% survival rate' to one with a '10% death rate'", "frm", "Same facts, different presentation."),
   ("After news of a plane crash, people drive instead of flying", "avl", "Recent, vivid events seem more likely."),
   ("A student plans to revise every evening but watches series instead", "sc", "Knows what is best but does not do it."),
   ("Students buy the same brand of trainers as their friends", "herd", "Following the group.")], hl=True),
 mcq("E-2.4-02", "A company automatically enrols every worker in a pension plan, with the option to leave. This is:", [
   ("A default choice (nudge)", True, "Uses inertia: most people stay in the default."), ("Mandated choice", False, "Workers are not forced to choose actively."),
   ("A subsidy", False, "No payment changes."), ("Command and control", False, "Leaving is allowed.")], hl=True),
 mcq("E-2.4-03", "Which business objective is described: 'The firm aims for profits that keep shareholders content rather than the highest possible profit'?", [
   ("Satisficing", True, ""), ("Profit maximisation", False, ""), ("Market share", False, ""), ("Corporate social responsibility", False, "")], hl=True),
 multi("E-2.4-04", "Which are assumptions of rational consumer choice? Choose all that apply.", [
   ("Consistent preferences", True, ""), ("Perfect information", True, ""), ("Utility maximisation", True, ""), ("Concern for fairness", False, "That is bounded selfishness, a behavioural idea.")], hl=True),
 mcq("E-2.4-05", "A criticism of nudges is that:", [
   ("Their effects may be small or fade, and someone must decide what behaviour is 'good'", True, ""), ("They are always very expensive", False, "They are usually cheap."),
   ("They remove consumers' freedom of choice", False, "They keep choice."), ("They always raise prices", False, "They do not change prices much.")], hl=True),
]
e24 = [
 {"id": "E-2.4-P1b", "paper": "P1", "hl": True, "kind": "p1b", "marks": 15, "minutes": 30, "minWords": 450, "diagram": False,
  "title": "Paper 1 (b) HL: nudges vs traditional policy",
  "prompt": "Using real-world examples, evaluate the use of nudges by governments to change consumer behaviour. [15]",
  "keyTerms": ["nudge|nudges", "behavioural economics", "choice architecture", "default", "bounded rationality|bounded self-control", "rational|rationality", "tax|regulation|ban", "freedom|choice"],
  "defineTerm": "nudge",
  "checklist": [check("def", "I define nudges and choice architecture, and explain the behavioural limits they work on."),
                check("ex", "I develop at least one real example (e.g. pension auto-enrolment, organ-donation defaults, food placement)."),
                check("pro", "I explain strengths: low cost, freedom of choice preserved, can be effective."),
                check("con", "I explain limits: small or fading effects, ethics (who decides), firms' counter-nudges, not enough for large externalities."),
                check("alt", "I compare with taxes, subsidies or regulation."),
                check("judge", "I reach a supported judgement.")],
  "model":
  "A **nudge** is a change in **choice architecture**, the way options are presented, that steers behaviour without banning any option or significantly changing prices. Nudges are based on **behavioural economics**, which shows that people are not perfectly rational: they have **bounded rationality** and **bounded self-control**, and they rely on rules of thumb such as sticking with the default.\n\n"
  "The best-known example is **pension auto-enrolment**. When workers must actively choose to join a pension plan, many never do, although they intend to save. When enrolment is the default and workers can opt out, participation rises sharply because of inertia. The United Kingdom made auto-enrolment a legal duty for employers from 2012, and participation in workplace pensions rose substantially afterwards. Similar defaults are used for organ donation in several European countries.\n\n"
  "Nudges have clear strengths. They are **cheap**, because no taxes or subsidies are needed. They **preserve freedom of choice**, so people who really prefer another option can still choose it, which avoids the welfare loss that bans can cause. And they work with how people actually behave, rather than assuming perfect rationality.\n\n"
  "However, there are limits. The effects of some nudges, such as information labels, are small and may fade as people get used to them. Nudges raise an **ethical** question: who decides which behaviour is 'good', and is it acceptable to influence people without their noticing? Firms also use choice architecture, often to sell more of exactly the products governments want to discourage, so a government nudge may be outweighed. Finally, where a behaviour causes large **external costs**, such as heavy pollution, a gentle nudge is unlikely to be enough: a Pigouvian tax or regulation may be needed to change behaviour on the scale required.\n\n"
  "Nudges therefore work best as a **complement** to traditional policy. For problems that are mainly about self-control and inertia, such as saving for retirement, they can be very effective at low cost. For problems involving large externalities or addiction, such as tobacco, they should support taxes and regulation rather than replace them.\n\n"
  "On balance, nudges are a valuable and low-cost tool where poor decisions come from inertia or limited attention, but they cannot replace price-based or legal policies when the stakes for third parties are high."},
]

# ---------------- 1.1
ppc = {"w": 10, "h": 10, "xLabel": "Good X", "yLabel": "Good Y", "title": "Production possibilities curve (PPC)",
  "lines": [{"id": "a", "label": "", "color": "x", "pts": [[0, 8], [3, 7.5]]}, {"id": "b", "label": "", "color": "x", "pts": [[3, 7.5], [5.5, 5.8]]},
            {"id": "c", "label": "", "color": "x", "pts": [[5.5, 5.8], [7.3, 3]]}, {"id": "d", "label": "PPC", "color": "x", "pts": [[7.3, 3], [8, 0]]}],
  "points": [{"x": 3, "y": 7.5, "label": "A", "guide": False}, {"x": 5.5, "y": 5.8, "label": "B", "guide": False}, {"x": 3.5, "y": 3.5, "label": "C (unemployment)", "guide": False},
             {"x": 7.5, "y": 7, "label": "D (unattainable)", "guide": False}],
  "alt": "Concave PPC with points on, inside and outside the curve"}
n11 = [
 {"id": "scarcity", "title": "Scarcity, choice and opportunity cost", "body":
  "**Economics** studies how societies use **scarce** resources to satisfy unlimited wants. **Scarcity** means resources are limited relative to wants, so societies and individuals must make **choices**.\n\n"
  "Every choice has an **opportunity cost**: the value of the next best alternative given up. A government that spends on a new stadium gives up, say, a new hospital.\n\n"
  "**Factors of production** (resources): **land** (natural resources), **labour** (human effort), **capital** (man-made goods used in production, such as machines and buildings) and **entrepreneurship** (organising the other factors and taking risks). Their rewards: rent, wages, interest and profit."},
 {"id": "ppc", "title": "The production possibilities curve (PPC)", "body":
  "A **PPC** shows the maximum combinations of two goods an economy can produce with all its resources fully and efficiently employed, with given technology.",
  "diagrams": [ppc],
  "after": "- Points **on** the curve (A, B): productive efficiency, full employment of resources. Moving from A to B means producing more X and less Y: the **opportunity cost** of the extra X is the Y given up.\n"
  "- A point **inside** (C): **unemployment** or inefficient use of resources.\n"
  "- A point **outside** (D): unattainable now.\n"
  "- The curve is usually **concave** (bowed out): **increasing opportunity cost**, because resources are not equally suited to producing both goods. A straight-line PPC shows **constant opportunity cost**.\n"
  "- **Actual growth**: a move from inside towards the curve (using unemployed resources). **Growth in production possibilities** (potential growth): an outward shift of the whole curve, from more or better resources or technology."},
 {"id": "questions", "title": "The basic economic questions and economic systems", "body":
  "Every society must answer: **what** to produce, **how** to produce it, and **for whom**.\n\n"
  "- In a **free market economy**, prices and private decisions answer these questions.\n"
  "- In a **planned (command) economy**, the government decides (for example the Soviet economy, which included Kazakhstan until 1991).\n"
  "- **Mixed economies** combine the two; all real economies are mixed, with different balances.\n\n"
  "Kazakhstan's move from central planning towards a market economy after 1991 is a large real-world example of changing how these questions are answered."},
 {"id": "flow", "title": "The circular flow of income", "body":
  "In the simple **circular flow**, households supply factors of production to firms and receive incomes; households spend these incomes on firms' goods and services. Money flows one way, real goods and factor services the other.\n\n"
  "**Leakages (withdrawals)** take income out of the flow: **saving, taxes and imports**. **Injections** add to it: **investment, government spending and exports**. If injections exceed leakages, national income grows; if leakages exceed injections, it shrinks. This model returns in Unit 3."},
 {"id": "sust", "title": "Sustainability and the key concepts", "body":
  "**Sustainability** means meeting present needs without compromising the ability of future generations to meet theirs. Economics also studies **economic well-being**, **equity**, **efficiency**, **change**, **interdependence** and **intervention**: the nine key concepts are scarcity, choice, efficiency, equity, economic well-being, sustainability, change, interdependence and intervention. They are the lenses used in the IA."},
]
t11 = [
 {"term": "Scarcity", "def": "The condition in which resources are limited relative to unlimited human wants."},
 {"term": "Opportunity cost", "def": "The value of the next best alternative given up when a choice is made."},
 {"term": "Factors of production", "def": "The resources used to produce goods and services: land, labour, capital and entrepreneurship."},
 {"term": "Capital", "def": "Man-made goods used to produce other goods, such as machinery, tools and buildings."},
 {"term": "Production possibilities curve (PPC)", "def": "A curve showing the maximum combinations of two goods an economy can produce with full and efficient use of its resources and given technology."},
 {"term": "Free market economy", "def": "An economy in which resource allocation is decided by prices and private individuals and firms."},
 {"term": "Planned economy", "def": "An economy in which the government decides what, how and for whom to produce."},
 {"term": "Mixed economy", "def": "An economy that combines market allocation with government intervention."},
 {"term": "Circular flow of income", "def": "A model of how income, spending and factor services flow between households, firms and other sectors."},
 {"term": "Sustainability", "def": "Meeting present needs without compromising the ability of future generations to meet their own needs."},
]
ppc_area = {**ppc, "title": "Production possibilities"}
i11 = [
 mcq("E-1.1-01", "A student chooses to study on Saturday instead of working a shift that pays 10,000 ₸ or going to a football match. If the football match was the next best alternative, the opportunity cost is:", [
   ("The football match", True, "Opportunity cost is the next best alternative only."), ("10,000 ₸ plus the football match", False, "Only the single next best alternative counts."),
   ("Zero, because studying is free", False, "Every choice has an opportunity cost."), ("The study time", False, "That is what was chosen.")]),
 classify("E-1.1-02", "Classify each as a factor of production.", [("land", "Land"), ("labour", "Labour"), ("capital", "Capital"), ("ent", "Entrepreneurship")], [
   ("Oil reserves under the Caspian Sea", "land", "A natural resource."), ("A combine harvester on a wheat farm", "capital", "A man-made good used to produce."),
   ("A teacher's work in a classroom", "labour", "Human effort."), ("Someone who starts a delivery business and takes the risk", "ent", "Organising and risk-taking."),
   ("A factory building", "capital", ""), ("Fertile farmland", "land", "")]),
 classify("E-1.1-03", "What does each point on a PPC diagram represent?", [("on", "Efficient: on the curve"), ("in", "Unemployment: inside"), ("out", "Unattainable now: outside")], [
   ("An economy in recession with many unemployed workers", "in", ""), ("An economy using all resources efficiently", "on", ""),
   ("Output the economy could produce only with more resources or better technology", "out", "")]),
 mcq("E-1.1-04", "Why is a PPC usually drawn bowed outwards (concave)?", [
   ("Resources are not equally suited to producing both goods, so opportunity cost increases", True, "Moving resources that are less suited raises the cost of each extra unit."),
   ("Because the economy has unemployment", False, "Unemployment is a point inside."), ("Because technology improves over time", False, "That shifts the curve."),
   ("Because opportunity cost is constant", False, "Constant opportunity cost gives a straight line.")]),
 multi("E-1.1-05", "Which would shift a country's PPC outwards? Choose all that apply.", [
   ("A rise in the size of the labour force", True, "More resources."), ("Better technology", True, ""), ("Investment in new capital", True, ""),
   ("A fall in unemployment", False, "That moves a point from inside towards the curve (actual growth), not the curve."), ("Improved education and training", True, "Better-quality labour (human capital).")]),
 classify("E-1.1-06", "Leakage or injection in the circular flow?", [("leak", "Leakage"), ("inj", "Injection")], [
   ("Saving", "leak", ""), ("Taxes", "leak", ""), ("Imports", "leak", ""), ("Investment", "inj", ""), ("Government spending", "inj", ""), ("Exports", "inj", "")]),
 numeric("E-1.1-07", "On a straight-line PPC, an economy can produce either {x} tonnes of wheat or {y} computers. What is the opportunity cost of 1 tonne of wheat, in computers?",
   {"x": [100, 500, 50], "y": [200, 2000, 100]}, answer="y/x", solution="With constant opportunity cost: {y} computers ÷ {x} tonnes = **{=y/x}** computers per tonne of wheat."),
]
e11 = [
 {"id": "E-1.1-P1a", "paper": "P1", "kind": "p1a", "marks": 10, "minutes": 20, "minWords": 250, "diagram": True,
  "title": "Paper 1 (a): the PPC",
  "prompt": "Using a production possibilities curve, explain the concepts of scarcity, choice and opportunity cost. [10]",
  "keyTerms": ["production possibilities curve|PPC", "scarcity|scarce", "choice", "opportunity cost", "resources|factors of production", "efficient|efficiency", "unemployment|unemployed"],
  "defineTerm": "scarcity",
  "checklist": [check("def", "I define scarcity, choice and opportunity cost."),
                check("diag", "My PPC diagram has labelled axes, a concave curve, a point inside and outside, and a movement along the curve."),
                check("expl", "I explain each concept using points on the diagram (e.g. A → B shows the opportunity cost of extra X).")],
  "model":
  "**Scarcity** is the condition in which resources are limited relative to unlimited human wants. Because of scarcity, societies must make **choices** about how to use resources, and every choice has an **opportunity cost**: the value of the next best alternative forgone.\n\n"
  "A **production possibilities curve** (PPC) shows the maximum combinations of two goods, here consumer goods and capital goods, that an economy can produce when all its resources are fully and efficiently employed, with given technology.\n\n"
  "Scarcity is shown by the curve itself: points outside it, such as D, are unattainable with current resources. However much a society wants, it cannot produce beyond its PPC.\n\n"
  "Choice is shown by the fact that the economy must choose one point on (or inside) the curve. It can produce at A, with many capital goods and few consumer goods, or at B, with more consumer goods and fewer capital goods, but not both.\n\n"
  "Opportunity cost is shown by moving along the curve. Moving from A to B increases the output of consumer goods, but only by moving resources out of capital goods: the fall in capital goods is the opportunity cost of the extra consumer goods. Because the PPC is concave, each extra unit of consumer goods costs more capital goods than the one before, since the resources transferred are less and less suited to producing consumer goods: **increasing opportunity cost**.\n\n"
  "A point inside the curve, such as C, shows unemployed or inefficiently used resources: the economy could produce more of both goods at no opportunity cost by using them, which shows that scarcity makes waste costly."},
]

# ---------------- 1.2
n12 = [
 {"id": "social", "title": "Economics as a social science", "body":
  "Economics is a **social science**: it studies human behaviour, which is less predictable than the behaviour of particles. Economists build **models**, simplified representations of reality, and test **theories** against evidence.\n\n"
  "- **Positive economics** describes and explains what *is* and can be tested with evidence ('a rise in the minimum wage reduced youth employment by 2%').\n"
  "- **Normative economics** involves value judgements about what *ought* to be ('the minimum wage should be raised').\n\n"
  "**Ceteris paribus** (all other things equal) lets economists study the effect of one variable at a time. Economists use **assumptions** to simplify, then test whether the model's predictions hold."},
 {"id": "micro", "title": "Microeconomics and macroeconomics", "body":
  "- **Microeconomics** studies individual consumers, firms and markets (Unit 2).\n"
  "- **Macroeconomics** studies the economy as a whole: total output, unemployment, inflation, growth (Unit 3).\n"
  "- **The global economy** studies trade, exchange rates and development (Unit 4)."},
 {"id": "history", "title": "How economic thinking has changed", "body":
  "- **Adam Smith** (1776): self-interest and competition, guided by the 'invisible hand' of the market, can promote the good of society.\n"
  "- **Classical and neoclassical economists**: markets tend towards equilibrium; rational individuals maximise utility and profit.\n"
  "- **Karl Marx**: capitalism leads to inequality and conflict between workers and owners.\n"
  "- **John Maynard Keynes** (1930s): markets can stay in deep recession; governments should manage total demand.\n"
  "- **Monetarists and new classical economists** (from the 1970s): emphasis on controlling inflation and on free markets.\n"
  "- **Behavioural economics** (from the 1970s): people are not always rational.\n"
  "- **Circular economy and sustainability**: newer models that treat the environment as a limit on growth.\n\n"
  "Economic thinking changes as the world changes and as evidence accumulates."},
]
t12 = [
 {"term": "Positive economics", "def": "Statements about what is, which can be tested with evidence."},
 {"term": "Normative economics", "def": "Statements involving value judgements about what ought to be."},
 {"term": "Ceteris paribus", "def": "All other things being equal; holding other variables constant."},
 {"term": "Economic model", "def": "A simplified representation of reality used to explain and predict economic behaviour."},
 {"term": "Microeconomics", "def": "The study of individual consumers, firms and markets."},
 {"term": "Macroeconomics", "def": "The study of the economy as a whole."},
]
i12 = [
 classify("E-1.2-01", "Positive or normative statement?", [("pos", "Positive"), ("norm", "Normative")], [
   ("Kazakhstan's population was larger in 2025 than in 2015", "pos", "Can be checked with data."), ("The government should spend more on public transport", "norm", "'Should' signals a value judgement."),
   ("A tax on sugary drinks reduces their consumption", "pos", "Testable claim, even if it turns out false."), ("Income inequality is too high", "norm", "'Too high' is a judgement."),
   ("Raising interest rates will lower inflation", "pos", "A testable prediction.")]),
 mcq("E-1.2-02", "Why do economists use the assumption of ceteris paribus?", [
   ("To isolate the effect of one variable by holding others constant", True, ""), ("Because other variables never change", False, "They do; the assumption is a tool."),
   ("To make normative judgements", False, ""), ("Because economics is an exact science", False, "")]),
 classify("E-1.2-03", "Microeconomics or macroeconomics?", [("mi", "Microeconomics"), ("ma", "Macroeconomics")], [
   ("The effect of a tax on the price of cigarettes", "mi", ""), ("The national rate of inflation", "ma", ""), ("Why a firm raises its prices", "mi", ""),
   ("Total unemployment in Kazakhstan", "ma", ""), ("The market for apartments in Almaty", "mi", "")]),
 match("E-1.2-04", "Match the economist or school to the idea.", [
   ("Adam Smith", "The invisible hand of the market"), ("John Maynard Keynes", "Governments should manage total demand in a recession"),
   ("Karl Marx", "Conflict between workers and owners of capital"), ("Behavioural economists", "People use biases and rules of thumb")]),
]
save({"id": "E-2.4", "intro": "HL only. How real consumers and firms depart from the 'rational' assumptions of standard theory, and how choice architecture and nudges use this.",
      "misconception": {"wrong": "Behavioural economics proves that standard demand and supply theory is wrong.", "right": "It shows where the assumptions fail and why. The standard model is still useful; behavioural insights refine it and suggest new policies.", "hl": True},
      "notes": n24, "keyTerms": t24, "items": i24, "exam": e24})
save({"id": "E-1.1", "intro": "Scarcity, choice and opportunity cost, the production possibilities curve, the circular flow of income and the key concepts.",
      "misconception": {"wrong": "A fall in unemployment shifts the PPC outwards.", "right": "Using unemployed resources moves the economy from inside the PPC towards it. Only more or better resources, or better technology, shift the curve."},
      "notes": n11, "keyTerms": t11, "items": i11, "exam": e11})
save({"id": "E-1.2", "intro": "How economists think: models and assumptions, positive and normative statements, micro and macro, and how economic ideas have changed.",
      "notes": n12, "keyTerms": t12, "items": i12, "exam": []})
