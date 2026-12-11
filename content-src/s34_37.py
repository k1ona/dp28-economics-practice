import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

X, Y = "Real GDP", "Price level"
AD = lambda shift=0, lab="AD", dash=False, id=None: line(id or ("AD2" if dash else "AD"), lab, "d", [0 + shift, 9], [11.25 + shift, 0], dash)
SRAS = line("SRAS", "SRAS", "s", [0, 1], [12, 10.6])

# ---------- 3.4 inequality and poverty
lor = lambda x, k=2.2: 100*(x/100)**k
lorenz = diagram("Lorenz curve: the further it bows away from the line of equality, the more unequal the distribution",
  [line("eq", "Line of equality", "x", [0, 0], [100, 100]), curve("L1", "Lorenz curve", "d", lor, 0, 100, labelAt=[72, 44]),
   curve("L2", "More unequal", "s", lambda x: lor(x, 4), 0, 100, dash=True, labelAt=[78, 30])],
  "Cumulative % of population", "Cumulative % of income", w=100, h=100,
  regions=[{"id": "A", "pts": [[0, 0], [100, 100]] + [[100 - i*2.5, round(lor(100 - i*2.5), 2)] for i in range(1, 40)], "fill": "a", "shade": True, "tag": "A"}],
  marks=[{"x": 68, "y": 14, "text": "B"}])
n34 = [
 {"id": "concepts", "title": "Equality, equity, income and wealth", "body":
  "- **Income** is a flow (earnings per year); **wealth** is a stock (assets owned: property, savings, shares). Wealth is usually far more unequally distributed than income.\n"
  "- **Equality** means everyone has the same; **equity** means fairness. Most debates are about how much inequality is fair.\n"
  "- **Inequality of opportunity** (unequal access to education, health care, jobs) is widely seen as unfair even by those who accept some inequality of outcome."},
 {"id": "measure", "title": "Measuring inequality: the Lorenz curve and Gini coefficient", "body":
  "The **Lorenz curve** plots the cumulative share of income received by the cumulative share of the population, from poorest to richest. Perfect equality is the 45° **line of equality**; the more the curve bows away from it, the more unequal the distribution.\n\n"
  "The **Gini coefficient** = area A ÷ (area A + area B), where A is between the line of equality and the Lorenz curve and B is under the Lorenz curve. It ranges from **0** (perfect equality) to **1** (one person has everything); sometimes shown as 0–100.\n\n"
  "**Limitations**: one number cannot show *where* the inequality is (the top or the bottom); different Lorenz curves can give the same Gini; income data may miss informal income and the very rich; it does not measure wealth or opportunity. Other measures: **income shares** (e.g. top 10% vs bottom 40%), the **Palma ratio**.",
  "diagrams": [lorenz]},
 {"id": "poverty", "title": "Poverty", "body":
  "- **Absolute poverty**: income below what is needed for basic necessities (food, shelter, clothing). The World Bank's international poverty line is set in US dollars per person per day at PPP (check the current value on the World Bank's site before quoting it).\n"
  "- **Relative poverty**: income well below the typical income in that society, often below 50% or 60% of median income.\n"
  "- **Multidimensional poverty**: deprivation in health, education and living standards together, measured by the **Multidimensional Poverty Index (MPI)** of UNDP and Oxford (OPHI).\n"
  "- Kazakhstan measures poverty against a **subsistence minimum** published by the government; the Bureau of National Statistics reports the share of people below it.\n\n"
  "**Difficulties of measurement**: setting a line is a value judgement; household surveys miss homeless people and informal income; prices differ between regions."},
 {"id": "causes", "title": "Causes and consequences of inequality and poverty", "body":
  "**Causes**: unequal ownership of factors of production (land, capital, inherited wealth); differences in education, skills and health (**human capital**); discrimination by gender, ethnicity or region; unemployment; technological change that raises the pay of skilled workers; globalisation; tax and benefit systems; regional differences (urban vs rural).\n\n"
  "**Consequences**: lower living standards and health for the poor; **lower intergenerational mobility** (poverty passed to children); under-investment in human capital, which lowers potential growth; social and political tension; higher crime; greater power of the rich over policy. Some argue a degree of inequality is needed to provide **incentives** to work, invest and take risks."},
 {"id": "tax", "title": "Taxation", "body":
  "- **Direct taxes** are taxes on income and wealth, paid directly to the government (personal income tax, corporate income tax, property tax).\n"
  "- **Indirect taxes** are taxes on spending (VAT, excise duties).\n\n"
  "- **Progressive tax**: the average tax rate rises as income rises (the rich pay a larger *share* of their income). This reduces inequality.\n"
  "- **Proportional (flat) tax**: everyone pays the same percentage.\n"
  "- **Regressive tax**: the average tax rate falls as income rises. Indirect taxes are regressive in effect, because low-income households spend a larger share of their income.\n\n"
  "- **Average tax rate** = total tax ÷ total income × 100. **Marginal tax rate** = the tax rate on the *last* unit of income earned (the rate in the highest tax band reached).\n\n"
  "Kazakhstan used a flat 10% personal income tax for many years; the new Tax Code in force from 2026 changed the rules, so check the current bands on the State Revenue Committee site (kgd.gov.kz) before quoting them."},
 {"id": "pol", "title": "Policies to reduce inequality and poverty", "body":
  "- **Progressive taxation**, taxes on wealth, property and inheritance.\n"
  "- **Transfer payments**: pensions, unemployment benefits, child benefits, **targeted social assistance** (Kazakhstan's ASP for low-income families).\n"
  "- **Investment in human capital**: free and better education and health care, especially for low-income and rural areas.\n"
  "- **Minimum wage** legislation.\n"
  "- **Universal basic income** (UBI): a regular payment to everyone, tested in some countries.\n"
  "- Policies against **discrimination**; improving access to credit (microfinance).\n\n"
  "**Evaluation**: higher taxes may reduce incentives to work or invest and encourage tax avoidance; benefits cost money (opportunity cost) and can create a 'poverty trap' if they are withdrawn as soon as people earn more; minimum wages may reduce employment if set too high; education spending works only in the long run but tackles causes rather than symptoms."},
]
t34 = [
 {"term": "Income", "def": "A flow of money received over a period of time, such as wages or interest."},
 {"term": "Wealth", "def": "The stock of assets owned at a point in time, such as property, savings and shares."},
 {"term": "Lorenz curve", "def": "A curve showing the cumulative share of income received by cumulative shares of the population."},
 {"term": "Gini coefficient", "def": "A measure of inequality equal to A ÷ (A + B) on a Lorenz diagram, from 0 (perfect equality) to 1."},
 {"term": "Absolute poverty", "def": "Having an income below the level needed to meet basic needs."},
 {"term": "Relative poverty", "def": "Having an income well below the typical income in one's society, e.g. below 50% of median income."},
 {"term": "Multidimensional Poverty Index (MPI)", "def": "A measure of poverty based on deprivations in health, education and living standards."},
 {"term": "Direct tax", "def": "A tax on income or wealth paid directly to the government."},
 {"term": "Indirect tax", "def": "A tax on spending on goods and services."},
 {"term": "Progressive tax", "def": "A tax where the average tax rate rises as income rises."},
 {"term": "Regressive tax", "def": "A tax where the average tax rate falls as income rises."},
 {"term": "Proportional tax", "def": "A tax where the average tax rate is the same at all income levels."},
 {"term": "Average tax rate", "def": "Total tax paid as a percentage of total income."},
 {"term": "Marginal tax rate", "def": "The tax rate paid on an additional unit of income."},
 {"term": "Transfer payment", "def": "A payment from the government to an individual with no good or service in return, such as a pension."},
 {"term": "Universal basic income", "def": "A regular, unconditional payment made by the government to every individual."},
]
i34 = [
 area("E-3.4-01", "Click **area A**, which is used to calculate the Gini coefficient.", lorenz, ["A"], "A is the area between the line of equality and the Lorenz curve. Gini = A ÷ (A + B)."),
 mcq("E-3.4-02", "A country's Gini coefficient rises from 0.28 to 0.36. This means:", [
   ("Income has become more unequally distributed", True, "Closer to 1 means more unequal."), ("Income has become more equal", False, "That would be a fall."),
   ("Average income has risen", False, "The Gini says nothing about the average."), ("Absolute poverty has fallen", False, "Not necessarily.")]),
 numeric("E-3.4-03", "On a Lorenz diagram, area A = {a} and area B = {b} (in square units). Calculate the Gini coefficient.", {"a": [500, 2500, 100], "b": [2500, 4500, 100]},
   answer="a/(a+b)", tol={"abs": 0.006}, dp=2, solution="Gini = A ÷ (A + B) = {a} ÷ {=a+b} = **{=a/(a+b)}**."),
 classify("E-3.4-04", "Progressive, proportional or regressive?", [("pr", "Progressive"), ("fl", "Proportional"), ("re", "Regressive")], [
   ("Everyone pays 10% of income", "fl", ""), ("0% on the first $10,000, 20% above it", "pr", "Average rate rises with income."),
   ("VAT on food, for households who spend a larger share of their income on food when poor", "re", ""),
   ("A fixed $100 annual charge per adult, whatever their income", "re", "It is a larger share of a small income.")]),
 numeric("E-3.4-05", "Income tax: 0% on the first $10,000, {r1}% on income from $10,001 to $40,000 and {r2}% on income above $40,000. A person earns ${y}. Calculate the total tax paid.",
   {"r1": [10, 20, 5], "r2": [25, 40, 5], "y": [42000, 90000, 2000]}, answer="30000*r1/100 + (y-40000)*r2/100", tol={"abs": 0.6}, unit="$",
   solution="Band 2: $30,000 × {r1}% = ${=30000*r1/100}. Band 3: (${y} − $40,000) × {r2}% = ${=(y-40000)*r2/100}. Total = **${=30000*r1/100 + (y-40000)*r2/100}**. The marginal rate is {r2}%; the average rate is {=(30000*r1/100 + (y-40000)*r2/100)/y*100|1}%."),
 numeric("E-3.4-06", "Income tax: 0% on the first $10,000, {r1}% on income from $10,001 to $40,000 and {r2}% above $40,000. Calculate the average tax rate of a person earning ${y}.",
   {"r1": [10, 20, 5], "r2": [25, 40, 5], "y": [42000, 90000, 2000]}, answer="(30000*r1/100 + (y-40000)*r2/100)/y*100", tol={"abs": 0.06}, unit="%", dp=1,
   solution="Tax = 30,000 × {r1}% + ({y} − 40,000) × {r2}% = ${=30000*r1/100 + (y-40000)*r2/100}. Average rate = tax ÷ income × 100 = **{=(30000*r1/100 + (y-40000)*r2/100)/y*100|1}%**."),
 classify("E-3.4-07", "Absolute, relative or multidimensional poverty?", [("ab", "Absolute"), ("re", "Relative"), ("mu", "Multidimensional")], [
   ("A family cannot afford enough food to meet basic nutritional needs", "ab", ""), ("A household earns less than 50% of the median income", "re", ""),
   ("A household lacks clean water, a child is out of school and an adult is malnourished", "mu", "Several deprivations at once.")]),
 multi("E-3.4-08", "Which are possible drawbacks of very high marginal tax rates on top incomes? Choose all that apply.", [
   ("Reduced incentives to work extra hours or take risks", True, ""), ("More tax avoidance and evasion", True, ""),
   ("Highly skilled workers moving abroad", True, "A 'brain drain'."), ("They always reduce tax revenue to zero", False, "No: revenue effects are uncertain.")]),
]
e34 = [
 exam_written("E-3.4-P1b", "P1", "p1b", 15, "Paper 1 (b): reducing income inequality",
   "Using real-world examples, evaluate the effectiveness of progressive taxation and transfer payments in reducing income inequality. [15]",
   ["progressive", "transfer payments|benefits|pensions", "Lorenz", "Gini", "incentive", "tax avoidance|evasion", "opportunity cost", "poverty trap", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define progressive taxation and transfer payments."), check("diag", "I draw a Lorenz curve shifting towards the line of equality."),
    check("mech", "I explain how each policy changes the distribution of disposable income."), check("ex", "I use real examples with detail (e.g. Kazakhstan's targeted social assistance, Nordic tax systems)."),
    check("eval", "I evaluate: incentives, avoidance, cost and opportunity cost, targeting, poverty trap, causes vs symptoms."),
    check("judge", "I reach a justified conclusion.")],
   "A **progressive tax** is one where the average tax rate rises as income rises. **Transfer payments** are payments from the government to individuals, such as pensions and social assistance, for which no good or service is provided in return. Both are used to reduce **income inequality**, which is shown by a Lorenz curve that bows away from the line of equality and measured by the Gini coefficient.\n\n"
   "**How they work.** A progressive tax takes a larger share of high incomes than of low incomes, so after-tax income is more equal than market income. Transfers raise the disposable income of the poorest households. Together they shift the Lorenz curve towards the line of equality and reduce the Gini coefficient. Countries with highly progressive taxes and generous transfers, such as the Nordic countries, have among the lowest Gini coefficients for disposable income in the world. In Kazakhstan, targeted social assistance (ASP) supports families whose income is below a set share of the subsistence minimum. [Use verified figures from the OECD, World Bank or stat.gov.kz in a real answer.]\n\n"
   "**Evaluation.** First, **incentives**: very high marginal tax rates may reduce the incentive to work, invest or start businesses, and encourage **avoidance**, **evasion** or skilled workers moving abroad; if so, the tax raises less than expected. Second, transfers have an **opportunity cost**: the money could fund education or infrastructure. Third, if benefits are withdrawn sharply as income rises, people may face a **poverty trap** where working more barely raises their income. Fourth, targeting is hard: means-tested benefits may miss eligible families, especially in rural areas and the informal sector, while universal benefits are expensive. Finally, taxes and transfers treat the **symptoms** of inequality (unequal incomes), not the **causes** (unequal education, health and opportunities).\n\n"
   "**In conclusion**, progressive taxes and transfers are effective at reducing inequality of disposable income in the short run, as the low Gini coefficients of high-tax countries show, provided tax collection is effective and benefits are well targeted. In the long run they work best combined with investment in education and health that tackles the causes of inequality.",
   diagram=True, defineTerm="progressive tax"),
]

# ---------- 3.5 monetary policy
mp = diagram("Expansionary monetary policy: lower interest rates raise C, I and net exports, so AD shifts right", [AD(-1.2), AD(0.4, "AD2", True), SRAS], X, Y,
  points=[pt(4.333, 4.467, "Y1", "PL1"), pt(5.222, 5.178, "Y2", "PL2")])
mm = diagram("The money market: the central bank sets the money supply; the interest rate is where money demand equals supply",
  [line("Dm", "Dm", "d", [0, 9], [9, 0]), line("Sm", "Sm", "s", [4, 0], [4, 9.6]), line("Sm2", "Sm2", "s", [6, 0], [6, 9.6], True)],
  "Quantity of money", "Interest rate", points=[pt(4, 5, "M1", "i1"), pt(6, 3, "M2", "i2")])
n35 = [
 {"id": "cb", "title": "Central banks and the goals of monetary policy", "body":
  "**Monetary policy** is the use of **interest rates** and the **money supply** by the **central bank** to influence aggregate demand. In Kazakhstan this is the **National Bank of Kazakhstan**, which sets the **base rate** and follows an **inflation-targeting** regime with a floating tenge (since 2015).\n\n"
  "Goals: **low and stable inflation** (often a target around 2–5%), low unemployment, stable growth, and sometimes exchange-rate stability. Central banks are usually **independent** of the government, so that politicians cannot loosen policy before elections."},
 {"id": "money", "title": "Money and interest rates", "body":
  "Money's functions: medium of exchange, store of value, unit of account. The **money supply** includes cash and bank deposits.\n\n"
  "The **interest rate** is the price of borrowing money. In a simple **money market**, the demand for money slopes down (at higher interest rates, people prefer to hold interest-bearing assets), and the central bank fixes the money supply. Increasing the money supply lowers the equilibrium interest rate.\n\n"
  "**Real interest rate = nominal interest rate − inflation rate.** If inflation is higher than the nominal rate, savers lose purchasing power.",
  "diagrams": [mm]},
 {"id": "tools", "title": "Tools of monetary policy", "body":
  "- **Policy (base) interest rate**: the rate at which the central bank lends to commercial banks; it guides all other interest rates.\n"
  "- **Open market operations**: buying government bonds puts money into banks' reserves (expansionary); selling them takes it out (contractionary).\n"
  "- **Minimum reserve requirements**: the share of deposits banks must hold as reserves; lowering it lets banks lend more.\n"
  "- **Quantitative easing (QE)**: large-scale buying of bonds and other assets to inject money when interest rates are already near zero."},
 {"id": "trans", "title": "How it works and how well", "body":
  "**Expansionary (easy) monetary policy** in a recession: lower interest rates → cheaper borrowing and less reward for saving → more consumption (C) and investment (I); often a weaker currency → more exports (X − M) → **AD shifts right**, raising real GDP and employment.\n\n"
  "**Contractionary (tight) monetary policy** against demand-pull inflation: higher rates → less C and I → AD shifts left.",
  "diagrams": [mp],
  "after": "**Strengths**: decided quickly by an independent central bank; small, gradual changes are possible; no direct effect on the budget deficit; no political pressure.\n\n"
  "**Limitations**: **time lags** (about 18–24 months to affect inflation fully); in a deep recession low **confidence** means households and firms may not borrow even at very low rates (**liquidity trap**: rates cannot go much below zero); it cannot fix **cost-push** inflation without hurting output; it affects the whole economy, not one region; in economies where many loans are in foreign currency or where many people do not use banks, its effect is weaker."},
 {"id": "hlmc", "hl": True, "title": "HL: money creation", "body":
  "Commercial banks **create money** when they lend. A bank keeps a fraction of each deposit as reserves (the **reserve requirement**) and lends the rest; the loan is spent and deposited in another bank, which lends again, and so on.\n\n"
  "**Money multiplier = 1 ÷ reserve requirement.** With a 10% requirement, an initial deposit of $1,000 can support up to $10,000 of total deposits (a $9,000 increase in new money). In practice the effect is smaller because people hold cash and banks may keep extra reserves."},
]
t35 = [
 {"term": "Monetary policy", "def": "The use of interest rates and the money supply by the central bank to influence aggregate demand."},
 {"term": "Central bank", "def": "The institution that manages a country's currency, money supply and interest rates, and acts as banker to the government and to commercial banks."},
 {"term": "Inflation targeting", "def": "A monetary policy framework in which the central bank aims to keep inflation at or near an announced target."},
 {"term": "Base (policy) interest rate", "def": "The interest rate set by the central bank, which influences all other interest rates in the economy."},
 {"term": "Open market operations", "def": "The buying and selling of government bonds by the central bank to change the money supply."},
 {"term": "Minimum reserve requirement", "def": "The share of deposits that commercial banks must hold as reserves."},
 {"term": "Quantitative easing", "def": "Large-scale purchases of financial assets by a central bank to increase the money supply when interest rates are near zero."},
 {"term": "Real interest rate", "def": "The nominal interest rate minus the rate of inflation."},
 {"term": "Money creation", "def": "The process by which commercial banks increase the money supply by lending out part of their deposits.", "hl": True},
]
i35 = [
 classify("E-3.5-01", "Expansionary or contractionary monetary policy?", [("ex", "Expansionary"), ("co", "Contractionary")], [
   ("Cutting the base rate", "ex", ""), ("Selling government bonds to banks", "co", "Takes money out of the system."),
   ("Raising the minimum reserve requirement", "co", "Banks can lend less."), ("Quantitative easing", "ex", ""), ("Raising the base rate to fight inflation", "co", "")]),
 numeric("E-3.5-02", "A bank pays {n}% interest on savings. Inflation is {i}%. Calculate the real interest rate.", {"n": [1, 16, 0.5], "i": [1, 16, 0.5]}, answer="n-i", tol={"abs": 0.01}, unit="%", dp=1,
   solution="Real rate = nominal − inflation = {n} − {i} = **{=n-i|1}%**. A negative real rate means savers lose purchasing power."),
 mcq("E-3.5-03", "Which is the correct transmission of a cut in interest rates?", [
   ("Cheaper borrowing → more consumption and investment → AD shifts right → higher real GDP", True, ""),
   ("Cheaper borrowing → SRAS shifts left → inflation", False, "Interest rates work mainly through AD."),
   ("Higher saving → more consumption", False, "Lower rates reduce the reward for saving."), ("Stronger currency → more exports", False, "Lower rates usually weaken the currency.")]),
 multi("E-3.5-04", "Why might a cut in interest rates fail to raise AD in a deep recession? Choose all that apply.", [
   ("Consumer and business confidence is very low", True, ""), ("Banks are unwilling to lend", True, ""),
   ("Rates are already near zero and cannot be cut much further", True, "The zero lower bound."), ("Interest rates have no effect on borrowing ever", False, "They usually do.")]),
 mcq("E-3.5-05", "Why is contractionary monetary policy less suitable for cost-push inflation?", [
   ("It reduces AD, which lowers output further when SRAS has already fallen", True, "It cuts inflation at the cost of a deeper fall in output and employment."),
   ("It always increases inflation", False, ""), ("It shifts SRAS left", False, ""), ("It has no effect on prices", False, "")]),
 numeric("E-3.5-06", "The reserve requirement is {r}%. Calculate the money multiplier.", {"r": [5, 25, 5]}, answer="100/r", tol={"abs": 0.011}, hl=True,
   solution="Money multiplier = 1 ÷ reserve requirement = 1 ÷ {=r/100} = **{=100/r}**."),
 mcq("E-3.5-07", "Why are central banks usually made independent of the government?", [
   ("So interest-rate decisions are not driven by short-term political goals such as elections", True, "This makes inflation targets more credible."),
   ("So they can set tax rates", False, "That is fiscal policy."), ("So they can avoid all time lags", False, ""), ("So they can fix the exchange rate", False, "")]),
]
e35 = [
 exam_written("E-3.5-P1a", "P1", "p1a", 10, "Paper 1 (a): monetary policy against inflation",
   "Explain how a central bank could use monetary policy to reduce demand-pull inflation. [10]",
   ["monetary policy", "central bank", "interest rate", "demand-pull", "aggregate demand|AD", "consumption", "investment", "exchange rate|appreciat", "price level"],
   [check("def", "I define monetary policy and demand-pull inflation."), check("diag", "My AD/AS diagram shows AD shifting left, with PL and Y falling."),
    check("chain", "I explain the chain: higher rate → borrowing dearer, saving more attractive → C and I fall (and appreciation → X − M falls) → AD left → lower inflation."),
    check("tools", "I mention another tool (open market operations, reserve requirements)."), check("ex", "I refer to a real central bank (e.g. the National Bank of Kazakhstan's base rate).")],
   "**Monetary policy** is the use of interest rates and the money supply by the central bank to influence aggregate demand. **Demand-pull inflation** occurs when AD grows faster than the economy's capacity to produce.\n\n"
   "To reduce demand-pull inflation, the central bank uses **contractionary monetary policy**. Its main tool is the policy interest rate; the National Bank of Kazakhstan, for example, raises its base rate when inflation is above target. A higher base rate raises the interest rates that commercial banks charge on loans and pay on deposits.\n\n"
   "Higher rates make borrowing more expensive, so households spend less on goods bought on credit, such as cars and housing, and the higher return on savings encourages saving instead of spending: **consumption falls**. Firms face higher costs of borrowing, so fewer investment projects are profitable: **investment falls**. Higher interest rates may also attract foreign capital and cause the currency to appreciate, making exports dearer and imports cheaper, so **net exports fall**.\n\n"
   "As C, I and (X − M) fall, **AD shifts left** from AD1 to AD2. In the diagram, the price level rises less, or falls, from PL1 to PL2, and real GDP falls from Y1 to Y2, reducing the inflationary gap. The central bank could also sell government bonds through **open market operations** or raise reserve requirements, reducing the money supply and banks' ability to lend.",
   diagram=True, defineTerm="monetary policy"),
]

# ---------- 3.6 fiscal policy
fp = diagram("Expansionary fiscal policy: more government spending or lower taxes shift AD right", [AD(-1.2), AD(0.4, "AD2", True), SRAS], X, Y,
  points=[pt(4.333, 4.467, "Y1", "PL1"), pt(5.222, 5.178, "Y2", "PL2")])
n36 = [
 {"id": "budget", "title": "The government budget", "body":
  "**Fiscal policy** is the use of **government spending and taxation** to influence aggregate demand (and, in the long run, potential output).\n\n"
  "**Revenue**: direct taxes, indirect taxes, sale of state assets, profits of state firms. In Kazakhstan, oil revenues flow to the **National Fund**, and transfers from it support the budget.\n\n"
  "**Spending**: **current** spending (wages of public employees, supplies), **capital** spending (roads, schools, hospitals: adds to potential output), and **transfer payments** (pensions, benefits).\n\n"
  "**Budget deficit**: spending > revenue in a year (financed by borrowing). **Budget surplus**: revenue > spending. **Public (government) debt** is the total accumulated stock of borrowing; it is often expressed as a % of GDP."},
 {"id": "tools", "title": "Expansionary and contractionary fiscal policy", "body":
  "- **Expansionary** (in a recession): raise G and/or cut taxes → AD shifts right → higher real GDP and employment.\n"
  "- **Contractionary** (against demand-pull inflation): cut G and/or raise taxes → AD shifts left.\n\n"
  "**Automatic stabilisers** work without any decision: in a recession, tax revenue falls automatically (incomes and spending fall) and spending on unemployment benefits rises, cushioning the fall in AD; in a boom the opposite happens. **Discretionary** fiscal policy is a deliberate change in spending or tax rates.",
  "diagrams": [fp]},
 {"id": "eval", "title": "Strengths and limitations", "body":
  "**Strengths**: can target specific sectors and regions; effective in a deep recession when monetary policy is stuck near zero interest rates (government spending directly adds to AD); capital spending also raises **potential output** (LRAS) in the long run; automatic stabilisers act quickly.\n\n"
  "**Limitations**:\n\n"
  "- **Time lags**: recognising the problem, passing the budget, and carrying out projects takes time.\n"
  "- **Crowding out**: government borrowing may raise interest rates and reduce private investment.\n"
  "- **Political constraints**: tax rises and spending cuts are unpopular; spending is hard to reverse.\n"
  "- **Public debt**: deficits add to debt; high debt raises interest costs (an opportunity cost) and may worry lenders, raising borrowing costs.\n"
  "- **Ricardian equivalence**: people may save tax cuts, expecting higher taxes later."},
 {"id": "mult", "hl": True, "title": "HL: fiscal policy and the multiplier", "body":
  "An increase in government spending has a **multiplied** effect on real GDP: ΔY = multiplier × ΔG, where multiplier = 1 ÷ (1 − MPC). With a multiplier of 2.5, $4bn of extra spending can raise real GDP by up to $10bn. The government can therefore close a deflationary gap with a smaller change in G than the size of the gap: **required ΔG = output gap ÷ multiplier**. The more of extra income that leaks into saving, taxes and imports, the smaller the multiplier."},
]
t36 = [
 {"term": "Fiscal policy", "def": "The use of government spending and taxation to influence the economy."},
 {"term": "Budget deficit", "def": "When government spending exceeds government revenue in a given year."},
 {"term": "Budget surplus", "def": "When government revenue exceeds government spending in a given year."},
 {"term": "Public debt", "def": "The total accumulated amount the government owes as a result of past borrowing."},
 {"term": "Current expenditure", "def": "Government spending on day-to-day items such as public-sector wages and supplies."},
 {"term": "Capital expenditure", "def": "Government spending on long-lasting assets such as roads, schools and hospitals."},
 {"term": "Automatic stabilisers", "def": "Taxes and transfer payments that change automatically with the business cycle, reducing its fluctuations."},
 {"term": "Discretionary fiscal policy", "def": "Deliberate changes in government spending or tax rates."},
 {"term": "Crowding out", "def": "A fall in private investment caused by higher interest rates resulting from government borrowing."},
]
i36 = [
 classify("E-3.6-01", "Current spending, capital spending or transfer payment?", [("cu", "Current"), ("ca", "Capital"), ("tr", "Transfer")], [
   ("Building a new highway", "ca", ""), ("Paying nurses' salaries", "cu", ""), ("State pensions", "tr", ""), ("Buying medicines for public hospitals", "cu", ""),
   ("Constructing new schools", "ca", ""), ("Unemployment benefits", "tr", "")]),
 numeric("E-3.6-02", "Government revenue is ${r}bn and government spending is ${g}bn. Calculate the budget balance (use a minus sign for a deficit).",
   {"r": [40, 90, 5], "g": [40, 100, 5]}, answer="r-g", tol={"abs": 0.01}, unit="$bn", solution="Budget balance = revenue − spending = {r} − {g} = **{=r-g}** (negative = deficit, positive = surplus)."),
 mcq("E-3.6-03", "Which is an automatic stabiliser?", [
   ("Unemployment benefit payments rising in a recession", True, "They rise without any new decision."), ("A new infrastructure programme announced by parliament", False, "That is discretionary."),
   ("An interest-rate cut", False, "That is monetary policy."), ("A one-off tax rebate", False, "Discretionary.")]),
 mcq("E-3.6-04", "Crowding out happens when:", [
   ("Government borrowing raises interest rates and reduces private investment", True, ""), ("Too many people use public services", False, ""),
   ("The central bank prints money", False, ""), ("Private firms provide public goods", False, "")]),
 multi("E-3.6-05", "Which are limitations of expansionary fiscal policy? Choose all that apply.", [
   ("Time lags in planning and carrying out projects", True, ""), ("It may increase public debt", True, ""), ("Possible crowding out", True, ""),
   ("It cannot affect AD at all", False, "It does affect AD.")]),
 numeric("E-3.6-06", "Real GDP is ${gap}bn below potential output. The multiplier is {k}. Calculate the increase in government spending needed to close the gap.",
   {"gap": [10, 60, 5], "k": [1.5, 4, 0.5]}, answer="gap/k", tol={"abs": 0.06}, unit="$bn", dp=1, hl=True,
   solution="ΔG = gap ÷ multiplier = {gap} ÷ {k} = **${=gap/k|1}bn**."),
 mcq("E-3.6-07", "Why can fiscal policy be more effective than monetary policy in a deep recession?", [
   ("Government spending adds directly to AD even when low confidence stops private borrowing", True, ""),
   ("It has no time lags", False, "It often has long lags."), ("It never increases debt", False, ""), ("It is decided by an independent central bank", False, "")]),
]
e36 = [
 exam_written("E-3.6-P1b", "P1", "p1b", 15, "Paper 1 (b): fiscal policy in a recession",
   "Using real-world examples, evaluate the effectiveness of expansionary fiscal policy in reducing unemployment during a recession. [15]",
   ["fiscal policy", "government spending", "taxes|tax cut", "aggregate demand|AD", "multiplier", "cyclical", "time lag", "crowding out", "debt|deficit", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define fiscal policy and cyclical unemployment."), check("diag", "I show AD shifting right closing a deflationary gap (Keynesian AS is a good choice)."),
    check("mech", "I explain the chain from G/T to AD to output and employment (and the multiplier)."),
    check("ex", "I use real examples (e.g. Kazakhstan's anti-crisis spending funded from the National Fund, other countries in 2008–09 or 2020)."),
    check("eval", "I evaluate: lags, crowding out, debt, size of multiplier, structural vs cyclical unemployment, supply-side benefits of capital spending."),
    check("judge", "I reach a justified conclusion.")],
   "**Fiscal policy** is the use of government spending and taxation to influence aggregate demand. In a recession, AD falls and firms need fewer workers, so **cyclical (demand-deficient) unemployment** rises.\n\n"
   "**How it works.** Expansionary fiscal policy means higher government spending (G) and/or lower taxes. Higher G adds directly to AD; lower income taxes raise disposable income and consumption. AD shifts right and, in the Keynesian range of AS where there is spare capacity, real GDP rises with little inflation. Firms hire more workers and cyclical unemployment falls. Through the **multiplier**, the final rise in real GDP is larger than the initial injection, as one person's spending becomes another's income.\n\n"
   "**Examples.** During the 2008–09 global financial crisis and again in 2020, many governments, including Kazakhstan's, launched anti-crisis programmes; Kazakhstan financed much of its spending with transfers from the oil-funded National Fund rather than new debt. [Add verified details from official sources.]\n\n"
   "**Evaluation.** First, **time lags**: large infrastructure projects take months or years to start, and the recession may be over by then. Second, **financing**: deficits increase public debt, and governments with high debt or limited savings may face rising borrowing costs; Kazakhstan's National Fund gave it more room than many countries. Third, **crowding out**: if government borrowing raises interest rates, private investment may fall, weakening the effect. Fourth, the **multiplier** may be small in an open economy where much extra income is spent on imports. Fifth, fiscal policy reduces **cyclical** unemployment but not **structural** unemployment, which needs supply-side policies. On the positive side, capital spending on roads or schools also raises potential output in the long run, and in a deep recession, when interest rates are near zero and confidence is low, fiscal policy may be the only effective tool.\n\n"
   "**In conclusion**, expansionary fiscal policy is effective at reducing cyclical unemployment in a deep recession, especially when it is timely, targeted at projects that can start quickly, and financed without excessive debt; its effectiveness is lower when lags are long, the multiplier is small or the unemployment is mainly structural.",
   diagram=True, defineTerm="fiscal policy"),
]

# ---------- 3.7 supply-side policies
ssp = diagram("Successful supply-side policies shift LRAS right: higher potential output without higher inflation",
  [line("LRAS", "LRAS1", "x", [4.2, 0], [4.2, 9.6]), line("LRAS2", "LRAS2", "x", [6, 0], [6, 9.6], True), line("AD", "AD1", "d", [0, 8.4], [10.5, 0]), line("AD2", "AD2", "d", [1.8, 8.4], [10.5, 1.44], True)], X, Y)
n37 = [
 {"id": "goal", "title": "What supply-side policies aim to do", "body":
  "**Supply-side policies** aim to increase the **quantity and quality of factors of production** and improve how markets work, so that **potential output (LRAS)** grows. If successful they allow growth **without inflation**, lower the **natural rate of unemployment**, and improve international **competitiveness**. Most take a long time to work.",
  "diagrams": [ssp]},
 {"id": "interv", "title": "Interventionist supply-side policies", "body":
  "The government takes an active role:\n\n"
  "- **Investment in human capital**: education, training and health care raise labour productivity.\n"
  "- **Investment in new technology** and research and development (R&D), grants to firms.\n"
  "- **Investment in infrastructure**: transport, energy, internet (for Kazakhstan, transit corridors between China and Europe such as the Trans-Caspian route).\n"
  "- **Industrial policies**: support for particular industries (diversification away from oil).\n\n"
  "**Evaluation**: long time lags; costly (opportunity cost, budget deficits); governments may 'pick losers'; but they can deliver large long-run gains and also add to AD in the short run."},
 {"id": "market", "title": "Market-based supply-side policies", "body":
  "These reduce government involvement to let markets work more efficiently:\n\n"
  "- **Encouraging competition**: deregulation, privatisation, trade liberalisation, anti-monopoly enforcement.\n"
  "- **Labour market reforms**: reducing the power of trade unions, reducing or abolishing minimum wages, making hiring and firing easier, reducing unemployment benefits to increase incentives to work.\n"
  "- **Incentive-related policies**: cutting personal income taxes (incentive to work) and business taxes (incentive to invest).\n\n"
  "**Evaluation**: can raise efficiency at low budget cost; but may **increase inequality** (weaker worker protection, lower benefits, tax cuts mainly helping high earners), cause job losses in the short run, and their effects on incentives are uncertain. Privatised monopolies need regulation."},
 {"id": "compare", "title": "Comparing demand-side and supply-side policies", "body":
  "- Demand-side (fiscal, monetary) policies manage **AD in the short run**; supply-side policies raise **potential output in the long run**.\n"
  "- Supply-side policies can reduce **structural** unemployment, which demand-side policies cannot.\n"
  "- Some policies do both: infrastructure spending raises AD now and LRAS later.\n"
  "- Supply-side policies are slow and their results are uncertain; demand-side policies cannot raise long-run growth on their own."},
]
t37 = [
 {"term": "Supply-side policies", "def": "Government policies that aim to increase the economy's potential output by improving the quantity and quality of factors of production and the efficiency of markets."},
 {"term": "Interventionist supply-side policies", "def": "Supply-side policies in which the government invests directly, e.g. in education, infrastructure and R&D."},
 {"term": "Market-based supply-side policies", "def": "Supply-side policies that reduce government intervention, e.g. deregulation, privatisation, labour market reforms and tax cuts."},
 {"term": "Human capital", "def": "The skills, knowledge, education and health of workers that make them productive."},
 {"term": "Industrial policy", "def": "Government policy to support the development of particular industries or sectors."},
 {"term": "Deregulation", "def": "Removing government rules that restrict competition or business activity."},
 {"term": "Privatisation", "def": "Transferring ownership of firms from the government to the private sector."},
 {"term": "Labour market reforms", "def": "Policies that make labour markets more flexible, such as reducing union power or changing minimum wages and benefits."},
]
i37 = [
 classify("E-3.7-01", "Interventionist or market-based supply-side policy?", [("in", "Interventionist"), ("mk", "Market-based")], [
   ("Government funding for vocational training", "in", ""), ("Privatising the state airline", "mk", ""), ("Building a new railway corridor", "in", ""),
   ("Cutting the corporate income tax rate", "mk", "Incentive-related."), ("Making it easier for firms to hire and fire workers", "mk", "Labour market reform."), ("Grants for R&D in renewable energy", "in", "")]),
 mcq("E-3.7-02", "Successful supply-side policies are shown on an AD/AS diagram as:", [
   ("LRAS shifting right", True, "Potential output rises."), ("AD shifting right", False, "That is demand-side."), ("SRAS shifting left", False, ""), ("LRAS shifting left", False, "")]),
 mcq("E-3.7-03", "Which type of unemployment are supply-side policies best suited to reduce?", [
   ("Structural", True, "Retraining and mobility tackle skills and location mismatches."), ("Cyclical", False, "That needs higher AD."), ("Seasonal", False, ""), ("None", False, "")]),
 multi("E-3.7-04", "Which are drawbacks of market-based labour market reforms? Choose all that apply.", [
   ("They may increase income inequality", True, ""), ("Workers may face less job security", True, ""), ("They always reduce efficiency", False, "They aim to raise it."),
   ("Lower benefits may push some households into poverty", True, "")]),
 mcq("E-3.7-05", "Why can infrastructure spending affect both AD and LRAS?", [
   ("Building it is government spending (AD now); using it raises productivity (LRAS later)", True, ""),
   ("Because it lowers interest rates", False, ""), ("Because it reduces imports", False, ""), ("It cannot", False, "")]),
]
e37 = [
 exam_written("E-3.7-P1b", "P1", "p1b", 15, "Paper 1 (b): supply-side policies and growth",
   "Using real-world examples, evaluate the view that interventionist supply-side policies are the best way to achieve long-term economic growth. [15]",
   ["supply-side", "interventionist", "market-based", "LRAS|potential output", "human capital|education|training", "infrastructure", "time lag", "opportunity cost", "inequality", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define supply-side policies and long-term growth."), check("diag", "I show LRAS shifting right."),
    check("mech", "I explain at least two interventionist policies and how they raise potential output."),
    check("ex", "I use real examples (e.g. Kazakhstan's education programmes, transport corridors, diversification policies)."),
    check("eval", "I compare with market-based policies and demand-side policies; time lags, costs, government failure, inequality."),
    check("judge", "I reach a justified conclusion.")],
   "**Supply-side policies** aim to increase potential output by improving the quantity and quality of factors of production and the efficiency of markets. **Long-term economic growth** is an increase in potential output, shown by a rightward shift of LRAS. **Interventionist** policies involve direct government investment.\n\n"
   "**The case for interventionist policies.** Investment in **education and training** raises the productivity of labour, so each worker produces more, shifting LRAS right. Investment in **infrastructure** lowers firms' transport and energy costs and opens new markets; for a landlocked country like Kazakhstan, transport corridors linking China and Europe can raise trade and investment. **R&D support** speeds up technological change, which is the main source of long-run growth. These policies also tackle market failures: private firms under-invest in education, research and infrastructure because of their positive externalities. [Use verified details of a real programme in your answer.]\n\n"
   "**Limitations.** They are **costly** and have an **opportunity cost**; financed by borrowing they add to public debt. They involve long **time lags**: a better-educated workforce takes a generation. There is a risk of **government failure**: money may be wasted on poorly chosen projects or industries ('picking losers'), or lost to corruption.\n\n"
   "**Market-based alternatives.** Deregulation, privatisation and stronger competition can raise efficiency at low cost to the budget, and tax incentives may encourage investment. However, they can increase inequality and job insecurity, and their effect on incentives is uncertain. Demand-side policies cannot by themselves raise long-run growth, though stable demand encourages investment.\n\n"
   "**In conclusion**, interventionist policies are essential for long-term growth because markets under-provide education, infrastructure and research, but they are 'best' only if well chosen and well managed. The most effective approach usually combines them with market-based policies that strengthen competition, within a stable macroeconomic framework.",
   diagram=True, defineTerm="supply-side policies"),
]

save({"id": "E-3.4", "intro": "How inequality and poverty are measured (Lorenz curve, Gini coefficient, poverty lines), their causes and consequences, and the role of taxes and transfers.",
      "misconception": {"wrong": "A progressive tax means the rich pay more money in tax.", "right": "A progressive tax means the rich pay a higher *percentage* (average tax rate) of their income. With a flat tax the rich also pay more money, but the same percentage."},
      "notes": n34, "keyTerms": t34, "items": i34, "exam": e34})
save({"id": "E-3.5", "intro": "How central banks use interest rates and the money supply to manage aggregate demand, and how well it works.",
      "misconception": {"wrong": "Monetary policy is the government changing taxes and spending.", "right": "Monetary policy is run by the central bank (interest rates, money supply). Taxes and spending are fiscal policy."},
      "notes": n35, "keyTerms": t35, "items": i35, "exam": e35})
save({"id": "E-3.6", "intro": "How governments use spending and taxes to manage the economy, automatic stabilisers, and the limits of fiscal policy.",
      "misconception": {"wrong": "A budget deficit and public debt are the same thing.", "right": "A deficit is a yearly flow (spending above revenue this year); debt is the accumulated stock of past borrowing."},
      "notes": n36, "keyTerms": t36, "items": i36, "exam": e36})
save({"id": "E-3.7", "intro": "Policies that raise the economy's productive capacity: interventionist and market-based supply-side policies and their trade-offs.",
      "misconception": {"wrong": "Supply-side policies shift SRAS.", "right": "Supply-side policies aim to shift LRAS (potential output). Some, like cutting business costs, also shift SRAS in the short run."},
      "notes": n37, "keyTerms": t37, "items": i37, "exam": e37})
