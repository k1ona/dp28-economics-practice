import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

X, Y = "Real GDP", "Price level"
AD = lambda shift=0, lab="AD", dash=False: line("AD" if not dash else "AD2", lab, "d", [0 + shift, 9], [11.25 + shift, 0], dash)
SRAS = lambda shift=0, lab="SRAS", dash=False: line("SRAS" if not dash else "SRAS2", lab, "s", [0 + shift, 1], [12 + shift, 10.6], dash)
LRAS = lambda x=5, lab="LRAS", dash=False: line("LRAS" if not dash else "LRAS2", lab, "x", [x, 0], [x, 9.6], dash)

cf = diagram("Equilibrium at full employment: AD = SRAS on the LRAS line", [AD(), SRAS(), LRAS()], X, Y, points=[pt(5, 5, "Yf", "PL")])
# Business cycle drawn as a curve
import math
bc = diagram("The business cycle: actual output fluctuates around the long-term growth trend",
  [line("trend", "Trend", "x", [0, 2], [10, 7]),
   curve("actual", "Actual real GDP", "d", lambda t: 2 + 0.5*t + 1.1*math.sin(t*1.3), 0, 9.6, n=80, labelAt=[9.6, 5.7])],
  "Time", "Real GDP", marks=[{"x": 1.21, "y": 4.2, "text": "peak"}, {"x": 3.62, "y": 2.0, "text": "trough"}])

n31 = [
 {"id": "flow", "title": "The circular flow of income", "body":
  "In the simplest model, **households** own the factors of production and sell them to **firms**, receiving **factor incomes** (wages, rent, interest, profit). Households spend this income on firms' goods and services. Income, output and expenditure flow round the economy and are equal in value.\n\n"
  "In a real economy some income leaves the flow (**leakages / withdrawals**): **saving (S)**, **taxes (T)** and spending on **imports (M)**. Other spending enters it (**injections**): **investment (I)**, **government spending (G)** and **exports (X)**.\n\n"
  "- If **injections > leakages**, the flow of income grows (economic activity expands).\n"
  "- If **leakages > injections**, it shrinks.\n"
  "- It is in equilibrium when **I + G + X = S + T + M**."},
 {"id": "gdp", "title": "Measuring economic activity: GDP and GNI", "body":
  "**Gross domestic product (GDP)** is the total value of all final goods and services produced **within a country** in a given period (usually a year). It can be measured three ways, which in principle give the same answer:\n\n"
  "- **Output method**: the value added by every industry.\n"
  "- **Income method**: the sum of all factor incomes.\n"
  "- **Expenditure method**: **C + I + G + (X − M)**.\n\n"
  "**Gross national income (GNI)** = GDP + income earned abroad by the country's residents − income earned in the country by foreign residents (**net factor income from abroad**). For Kazakhstan, GNI is below GDP because foreign investors in oil and mining send large profits home.\n\n"
  "- **Nominal GDP** is measured at current prices; **real GDP** removes the effect of inflation (measured at constant prices).\n"
  "- **GDP per capita** = GDP ÷ population: a rough measure of average living standards.\n"
  "- **Purchasing power parity (PPP)** adjusts for differences in the cost of living, so that incomes can be compared across countries.\n\n"
  "Kazakhstan's official national accounts are published by the Bureau of National Statistics (stat.gov.kz)."},
 {"id": "hlcalc", "hl": True, "title": "HL: calculations", "body":
  "- **Real GDP = nominal GDP ÷ GDP deflator × 100** (the deflator is a price index, base year = 100).\n"
  "- **GDP per capita = GDP ÷ population.**\n"
  "- **GNI = GDP + net income from abroad.**\n"
  "- **Growth rate of real GDP = (this year − last year) ÷ last year × 100.**"},
 {"id": "cycle", "title": "The business cycle", "body":
  "Real GDP grows over time (the **trend**, or **potential output**), but actual output fluctuates around it: **expansion → peak → contraction (recession: two consecutive quarters of falling real GDP) → trough → recovery**.\n\n"
  "- Actual output **below** potential: a **deflationary (recessionary) gap**: unemployment rises.\n"
  "- Actual output **above** potential: an **inflationary gap**: inflation rises.",
  "diagrams": [bc]},
 {"id": "limits", "title": "Limitations of GDP as a measure of well-being", "body":
  "- **Inequality**: GDP per capita is an average and says nothing about distribution.\n"
  "- **Unrecorded output**: the informal economy and unpaid work (caring, housework) are left out.\n"
  "- **Quality of life**: leisure, health, education, happiness and freedom are not measured.\n"
  "- **Environment**: depletion of resources and pollution are not subtracted; clean-up spending even *adds* to GDP.\n"
  "- **Composition of output**: spending on weapons counts the same as spending on schools.\n"
  "- **International comparisons** need PPP and are affected by exchange rates.\n\n"
  "**Alternatives**: the **Happiness Index** (World Happiness Report), the **OECD Better Life Index**, the **Happy Planet Index**, and green GDP. The **Human Development Index (HDI)** is studied in 4.8."},
]
t31 = [
 {"term": "Circular flow of income", "def": "A model showing how income, output and expenditure flow between households, firms, the government and the rest of the world."},
 {"term": "Leakages (withdrawals)", "def": "Income that leaves the circular flow: saving, taxes and imports."},
 {"term": "Injections", "def": "Spending that enters the circular flow: investment, government spending and exports."},
 {"term": "Gross domestic product (GDP)", "def": "The total value of all final goods and services produced within a country in a given period."},
 {"term": "Gross national income (GNI)", "def": "GDP plus net factor income from abroad: the income earned by a country's residents."},
 {"term": "Real GDP", "def": "GDP adjusted for inflation, measured at constant prices."},
 {"term": "Nominal GDP", "def": "GDP measured at current prices."},
 {"term": "GDP deflator", "def": "A price index used to convert nominal GDP into real GDP.", "hl": True},
 {"term": "Purchasing power parity (PPP)", "def": "An adjustment that converts figures to a common currency so they buy the same basket of goods in each country."},
 {"term": "Business cycle", "def": "Fluctuations of real GDP around its long-term trend: expansion, peak, contraction and trough."},
 {"term": "Recession", "def": "A fall in real GDP for two consecutive quarters."},
 {"term": "Potential output", "def": "The level of real GDP the economy can produce when all resources are fully employed (at the natural rate of unemployment)."},
]
i31 = [
 classify("E-3.1-01", "Leakage or injection?", [("l", "Leakage"), ("i", "Injection")], [
   ("Households put part of their income into savings accounts", "l", ""), ("A firm builds a new factory", "i", "Investment."),
   ("The government pays teachers' salaries", "i", "Government spending."), ("Kazakh households buy imported cars", "l", "Imports."),
   ("Foreign buyers purchase Kazakh wheat", "i", "Exports."), ("Income tax paid by workers", "l", "")]),
 numeric("E-3.1-02", "C = ${c}bn, I = ${i}bn, G = ${g}bn, X = ${x}bn and M = ${m}bn. Calculate GDP using the expenditure method.",
   {"c": [60, 120, 5], "i": [10, 40, 5], "g": [15, 40, 5], "x": [20, 60, 5], "m": [20, 60, 5]}, answer="c+i+g+x-m", tol={"abs": 0.01}, unit="$bn",
   solution="GDP = C + I + G + (X − M) = {c} + {i} + {g} + ({x} − {m}) = **${=c+i+g+x-m}bn**."),
 numeric("E-3.1-03", "Nominal GDP is ${n}bn and the GDP deflator is {d} (base year = 100). Calculate real GDP.",
   {"n": [100, 400, 10], "d": [105, 160, 5]}, answer="n/d*100", tol={"abs": 0.06}, unit="$bn", dp=1, hl=True,
   solution="Real GDP = nominal ÷ deflator × 100 = {n} ÷ {d} × 100 = **${=n/d*100|1}bn**."),
 numeric("E-3.1-04", "Real GDP grew from ${a}bn last year to ${b}bn this year. Calculate the growth rate (%).",
   {"a": [100, 300, 10], "g": [-4, 8, 0.5]}, derive={"b": "a*(1+g/100)"}, answer="g", tol={"abs": 0.06}, unit="%", dp=1,
   solution="Growth = ({=b|1} − {a}) ÷ {a} × 100 = **{g}%**."),
 numeric("E-3.1-05", "A country's GDP is ${gdp}bn. Its residents earn ${inc}bn abroad, and foreign residents earn ${out}bn in the country. Calculate GNI.",
   {"gdp": [150, 300, 10], "inc": [2, 10, 1], "out": [10, 30, 2]}, answer="gdp+inc-out", tol={"abs": 0.01}, unit="$bn", hl=True,
   solution="GNI = GDP + income from abroad − income paid abroad = {gdp} + {inc} − {out} = **${=gdp+inc-out}bn**. Countries with large foreign-owned oil and mining sectors often have GNI below GDP."),
 mcq("E-3.1-06", "Why might real GDP per capita be a poor measure of living standards?", [
   ("It ignores the distribution of income, unpaid work and environmental damage", True, "An average can hide large inequality, and GDP leaves out many things that affect well-being."),
   ("Because it includes inflation", False, "Real GDP removes inflation."),
   ("Because it is divided by population", False, "That is what makes it useful as an average."),
   ("Because it measures only exports", False, "It measures all final output.")]),
 match("E-3.1-07", "Match each stage of the business cycle with what usually happens.", [
   ("Expansion", "Real GDP rising, unemployment falling"), ("Peak", "Output above trend; inflationary pressure"),
   ("Contraction", "Real GDP falling, unemployment rising"), ("Trough", "Lowest point of output before recovery")]),
 mcq("E-3.1-08", "Which statement about the circular flow is correct?", [
   ("If injections exceed leakages, the level of national income rises", True, "More is being added to the flow than taken out."),
   ("Saving is an injection", False, "Saving is a leakage."),
   ("Exports are a leakage", False, "Exports are an injection: foreigners' spending enters the flow."),
   ("Income, output and expenditure are always different", False, "In the model they are equal.")]),
]
e31 = [
 exam_written("E-3.1-P1a", "P1", "p1a", 10, "Paper 1 (a): GDP and living standards",
   "Explain why GDP per capita may not be an accurate measure of the standard of living in a country. [10]",
   ["GDP per capita", "real", "inequality|distribution", "informal|unrecorded|unpaid", "environment|pollution|sustainab", "purchasing power parity|PPP", "quality of life|well-being|leisure"],
   [check("def", "I define GDP (and per capita)."), check("lim", "I explain at least three limitations, each with its consequence for measuring living standards."),
    check("ex", "I include an example for at least one limitation."), check("alt", "I mention a better or complementary measure.")],
   "**Gross domestic product (GDP)** is the total value of final goods and services produced within a country in a year; **GDP per capita** divides this by the population and is often used as an indicator of average living standards. However, it has several limitations.\n\n"
   "First, it is an **average**. If income is very unequally distributed, GDP per capita can rise while most households' incomes stay the same, so it can overstate the living standards of the typical person.\n\n"
   "Second, it leaves out **unrecorded activity**. Work in the informal economy and unpaid work such as caring for children or elderly relatives are not counted, although they add to well-being. In countries with a large informal sector, GDP understates actual output.\n\n"
   "Third, it ignores **quality of life**: leisure time, health, education, safety and political freedom all affect living standards but are not measured. A country where people work very long hours may have high GDP per capita but a lower quality of life.\n\n"
   "Fourth, it does not account for the **environment**. Pollution and the depletion of resources such as oil are not subtracted, and spending to clean up damage is even added to GDP, so growth can be overstated in terms of sustainable well-being.\n\n"
   "Finally, international comparisons must be adjusted for differences in the cost of living using **purchasing power parity (PPP)**, otherwise exchange-rate movements distort them.\n\n"
   "For these reasons, GDP per capita is usually combined with other measures such as the Human Development Index or the OECD Better Life Index.",
   defineTerm="GDP"),
]

# ---------- 3.2 AD/AS
shiftAD = diagram("An increase in aggregate demand: AD shifts right; real GDP and the price level rise", [AD(), AD(1.6, "AD2", True), SRAS()], X, Y,
  points=[pt(5, 5, "Y1", "PL1"), pt(5.8889, 5.7111, "Y2", "PL2")])
shiftSR = diagram("A rise in costs: SRAS shifts left; the price level rises and real GDP falls (stagflation)", [AD(), SRAS(), line("SRAS2", "SRAS2", "s", [0, 2.6], [12, 12.2], True)], X, Y,
  points=[pt(5, 5, "Y1", "PL1"), pt(4, 5.8, "Y2", "PL2")])
rec_gap = diagram("Deflationary (recessionary) gap: equilibrium output below potential output (Yf)", [AD(-1.4), SRAS(), LRAS(5)], X, Y,
  points=[pt(4.125, 4.3, "Ye", "PL")], ticks={"x": [{"v": 5, "label": "Yf"}]})
infl_gap = diagram("Inflationary gap: equilibrium output above potential output (Yf)", [AD(1.4), SRAS(), LRAS(5)], X, Y,
  points=[pt(5.875, 5.7, "Ye", "PL")], ticks={"x": [{"v": 5, "label": "Yf"}]})
def kas(y):
    # Keynesian AS: flat, then rising, then vertical near Yf = 8
    return 2 if y < 4 else 2 + 0.18*(y-4)**2.4 if y < 7.6 else 20
keyn = diagram("Keynesian AS: horizontal with spare capacity, rising as bottlenecks appear, vertical at full employment (Yf)",
  [curve("AS", "AS (Keynesian)", "s", lambda y: min(kas(y), 9.8), 0, 7.6, n=60, labelAt=[7.6, 9.4]), line("v", "", "s", [7.6, kas(7.599)], [7.6, 9.8]),
   line("AD1", "AD1", "d", [0, 4], [4.4, 0]), line("AD2", "AD2", "d", [2.2, 9.5], [9.5, 2.2], True)], X, Y,
  ticks={"x": [{"v": 7.6, "label": "Yf"}]})
lras = diagram("Long-run growth: an increase in the quantity or quality of resources shifts LRAS right", [LRAS(4), LRAS(6, "LRAS2", True), AD()], X, Y)

n32 = [
 {"id": "ad", "title": "Aggregate demand (AD)", "body":
  "**AD** is the total spending on an economy's goods and services at each price level in a given period: **AD = C + I + G + (X − M)**. The AD curve slopes down: a higher price level reduces real wealth, raises interest rates and makes exports less competitive.\n\n"
  "**Determinants that shift AD:**\n\n"
  "- **Consumption (C)**: consumer confidence, interest rates, wealth (house and share prices), income taxes, household debt.\n"
  "- **Investment (I)**: interest rates, business confidence, technology, corporate taxes, the level of demand.\n"
  "- **Government spending (G)**: political and economic priorities.\n"
  "- **Net exports (X − M)**: incomes in trading partners, exchange rates, trade policy. For Kazakhstan, world oil prices and demand in China, Russia and the EU matter a great deal.",
  "diagrams": [shiftAD]},
 {"id": "sras", "title": "Short-run aggregate supply (SRAS)", "body":
  "**SRAS** shows the quantity of real output firms will produce at each price level when wages and other input prices are fixed. It slopes up. It **shifts** with: wages, the prices of raw materials and energy, business taxes and subsidies, and supply shocks (a drought, a pipeline outage).\n\n"
  "A fall in SRAS raises the price level **and** lowers output: **stagflation** (cost-push inflation with rising unemployment).",
  "diagrams": [shiftSR]},
 {"id": "lras", "title": "Long-run aggregate supply: two views", "body":
  "**Monetarist / new classical view**: in the long run, wages and prices adjust fully, so **LRAS is vertical** at **potential output** (full employment, the natural rate of unemployment). AD changes affect only the price level in the long run. Any gap closes by itself: in a recession, wages fall, SRAS shifts right and output returns to potential, so there is little need for government intervention.\n\n"
  "**Keynesian view**: wages and prices are 'sticky' downwards, so an economy can stay in a recession with high unemployment for a long time. The Keynesian AS curve has three sections: **horizontal** (lots of spare capacity: more AD raises output without inflation), **upward-sloping** (bottlenecks appear) and **vertical** at full employment. This supports active government demand management.",
  "diagrams": [keyn]},
 {"id": "gaps", "title": "Short-run equilibrium, gaps and long-run growth", "body":
  "Short-run equilibrium is where **AD = SRAS**. Compared with potential output (where LRAS stands):\n\n"
  "- a **deflationary (recessionary) gap**: equilibrium output below Yf, with cyclical unemployment;\n"
  "- an **inflationary gap**: equilibrium output above Yf, with rising inflation;\n"
  "- **full-employment equilibrium** when AD = SRAS on LRAS.",
  "diagrams": [rec_gap, infl_gap],
  "after": "**Shifts in LRAS** (long-term growth in potential output) come from more or better **factors of production**: a larger labour force, better education and health (human capital), more physical capital, new technology, better institutions. On a PPC this is an outward shift."},
 {"id": "lrasd", "title": "LRAS shift", "body": "An increase in potential output shifts LRAS (and the PPC) outward.", "diagrams": [lras]},
 {"id": "mult", "hl": True, "title": "HL: the Keynesian multiplier", "body":
  "An injection of new spending creates income for others, who spend part of it, creating more income, and so on. The final increase in real GDP is a multiple of the initial injection.\n\n"
  "- **Multiplier = 1 ÷ (1 − MPC)** = **1 ÷ (MPS + MPT + MPM)**\n"
  "- MPC = marginal propensity to consume (the share of extra income spent on domestic goods); MPS, MPT and MPM are the shares saved, taxed and spent on imports.\n"
  "- **Change in real GDP = multiplier × change in injection.**\n\n"
  "Example: MPS = 0.1, MPT = 0.2, MPM = 0.2 → multiplier = 1 ÷ 0.5 = 2. An extra $10bn of government spending raises real GDP by $20bn (in the Keynesian range, before prices rise). Large leakages, especially high import spending, make the multiplier small."},
]
t32 = [
 {"term": "Aggregate demand (AD)", "def": "Total planned spending on an economy's goods and services at each price level: C + I + G + (X − M)."},
 {"term": "Consumption", "def": "Household spending on goods and services."},
 {"term": "Investment", "def": "Spending by firms on capital goods such as machinery and buildings."},
 {"term": "Short-run aggregate supply (SRAS)", "def": "The total output firms will produce at each price level when input prices are fixed."},
 {"term": "Long-run aggregate supply (LRAS)", "def": "The economy's potential output when all resources are fully employed; vertical in the monetarist/new classical view."},
 {"term": "Deflationary (recessionary) gap", "def": "The situation where equilibrium real GDP is below potential output, with cyclical unemployment."},
 {"term": "Inflationary gap", "def": "The situation where equilibrium real GDP is above potential output, creating inflationary pressure."},
 {"term": "Stagflation", "def": "Rising inflation together with falling output and rising unemployment, usually caused by a fall in SRAS."},
 {"term": "Keynesian multiplier", "def": "The ratio of the final change in real GDP to the initial change in an injection: 1 ÷ (1 − MPC).", "hl": True},
 {"term": "Marginal propensity to consume (MPC)", "def": "The share of an extra unit of income that is spent on domestic consumption.", "hl": True},
]
i32 = [
 classify("E-3.2-01", "Does each event shift AD or SRAS?", [("adr", "AD right"), ("adl", "AD left"), ("srl", "SRAS left"), ("srr", "SRAS right")], [
   ("Consumer confidence rises sharply", "adr", ""), ("The central bank raises interest rates", "adl", "Less borrowing for C and I."),
   ("World oil prices fall for an oil-importing country", "srr", "Lower input costs."), ("A national minimum wage rise raises firms' costs", "srl", ""),
   ("A recession in the main trading partner", "adl", "Exports fall."), ("The government cuts income tax", "adr", "More disposable income, more C.")]),
 shift("E-3.2-02", "A long drought destroys a large share of the country's harvest.", "S", "left",
   "Higher input costs and lower output capacity shift SRAS left: the price level rises and real GDP falls.",
   labels={"D": "AD", "S": "SRAS"}, prompt="Which curve moves, and which way? (Here D = AD and S = SRAS.)"),
 shift("E-3.2-03", "Business confidence rises and firms increase spending on new machinery.", "D", "right",
   "Investment is a component of AD, so AD shifts right: real GDP and the price level rise.", labels={"D": "AD", "S": "SRAS"},
   prompt="Which curve moves, and which way? (Here D = AD and S = SRAS.)"),
 mcq("E-3.2-04", "According to the monetarist/new classical model, in the long run an increase in AD leads to:", [
   ("A higher price level with no change in real GDP", True, "LRAS is vertical at potential output."),
   ("Higher real GDP and a constant price level", False, "That is the horizontal Keynesian section."),
   ("Lower real GDP", False, "No."), ("A permanent fall in unemployment below its natural rate", False, "Unemployment returns to the natural rate.")]),
 mcq("E-3.2-05", "In the horizontal section of the Keynesian AS curve, an increase in AD causes:", [
   ("Higher real GDP with no increase in the price level", True, "There is spare capacity, so output can rise without bidding up prices."),
   ("Only inflation", False, "That is the vertical section."), ("Lower employment", False, "No."), ("A fall in potential output", False, "No.")]),
 mcq("E-3.2-06", "Equilibrium real GDP is below potential output. This is:", [
   ("A deflationary (recessionary) gap, with cyclical unemployment", True, ""), ("An inflationary gap", False, "That is output above potential."),
   ("Full-employment equilibrium", False, ""), ("Stagflation", False, "Stagflation needs rising prices with falling output.")]),
 numeric("E-3.2-07", "MPS = {s}, MPT = {t} and MPM = {m}. Government spending rises by ${g}bn. Calculate the final change in real GDP.",
   {"s": [0.05, 0.2, 0.05], "t": [0.1, 0.25, 0.05], "m": [0.1, 0.3, 0.05], "g": [2, 20, 2]}, answer="g/(s+t+m)", tol={"abs": 0.06}, unit="$bn", dp=1, hl=True,
   solution="Multiplier = 1 ÷ (MPS + MPT + MPM) = 1 ÷ {=s+t+m} = {=1/(s+t+m)}. Change in real GDP = {=1/(s+t+m)} × {g} = **${=g/(s+t+m)|1}bn**."),
 numeric("E-3.2-08", "The MPC is {c}. Calculate the value of the multiplier.", {"c": [0.5, 0.9, 0.05]}, answer="1/(1-c)", tol={"abs": 0.011}, hl=True,
   solution="Multiplier = 1 ÷ (1 − MPC) = 1 ÷ {=1-c} = **{=1/(1-c)}**."),
 mcq("E-3.2-09", "Which would shift LRAS to the right?", [
   ("Improvements in the education and skills of the labour force", True, "Better human capital raises potential output."),
   ("A fall in interest rates", False, "Affects AD."), ("A rise in consumer confidence", False, "Affects AD."), ("A rise in oil prices", False, "Shifts SRAS left.")]),
]
e32 = [
 exam_written("E-3.2-P1a", "P1", "p1a", 10, "Paper 1 (a): causes of a recession",
   "Using an AD/AS diagram, explain two possible causes of a fall in real GDP. [10]",
   ["aggregate demand|AD", "aggregate supply|SRAS", "real GDP", "price level", "consumption|investment|exports", "costs|oil", "unemployment", "deflationary|recessionary"],
   [check("def", "I define real GDP or aggregate demand."), check("diag", "I draw two correct diagrams: AD shifting left; SRAS shifting left, with labels Y1, Y2, PL1, PL2."),
    check("ad", "I explain a demand-side cause with a chain (e.g. higher interest rates → less C and I → AD left)."),
    check("as", "I explain a supply-side cause (e.g. oil price rise → costs → SRAS left)."), check("ex", "I mention a real-world example.")],
   "**Real GDP** is the value of all final goods and services produced in an economy in a year, adjusted for inflation. A fall in real GDP can come from the demand side or the supply side of the economy.\n\n"
   "**1. A fall in aggregate demand.** AD is total spending, C + I + G + (X − M). Suppose the central bank raises interest rates sharply. Borrowing becomes more expensive, so households cut spending on cars and housing (C falls) and firms postpone investment projects (I falls). AD shifts left from AD1 to AD2. In the diagram, the new equilibrium is at a lower real GDP (Y2) and a lower price level (PL2). Firms need fewer workers, so cyclical unemployment rises and a deflationary gap opens. A recession in a major trading partner would have a similar effect through lower exports.\n\n"
   "**2. A fall in short-run aggregate supply.** Suppose world energy prices rise sharply for an energy-importing economy. Firms' costs of production rise, so at each price level they supply less output: SRAS shifts left from SRAS1 to SRAS2. In the second diagram, real GDP falls from Y1 to Y2 while the price level rises from PL1 to PL2: **stagflation**. A natural disaster or a drought that destroys part of a harvest would have the same effect.\n\n"
   "The difference matters for policy: a demand-side recession comes with lower inflation, while a supply-side one comes with higher inflation, which makes it harder to deal with using demand-side policies.",
   diagram=True, defineTerm="real GDP"),
]

# ---------- 3.3 Macro objectives
pc_sr = diagram("HL: the short-run Phillips curve: a trade-off between inflation and unemployment", [
  curve("SRPC", "SRPC", "s", lambda u: 0.6 + 14/(u+0.6), 1, 9.6, labelAt=[9.6, 2.0]), line("LRPC", "LRPC", "x", [5, 0], [5, 9.6])],
  "Unemployment (%)", "Inflation (%)", ticks={"x": [{"v": 5, "label": "natural rate"}]})
n33 = [
 {"id": "unemp", "title": "Low unemployment", "body":
  "**Unemployment** is when people of working age who are willing and able to work, and are actively looking for work, cannot find a job.\n\n"
  "**Unemployment rate = number unemployed ÷ labour force × 100**, where the **labour force** = employed + unemployed. People not looking for work (students, retired) are not in the labour force.\n\n"
  "**Measurement problems**: **hidden unemployment** (discouraged workers who stop looking; people in part-time work who want full-time work) is left out; the informal economy; averages hide differences between regions, ages and ethnic groups.\n\n"
  "**Types and causes:**\n\n"
  "- **Structural**: a mismatch between workers' skills or location and available jobs (decline of an industry, technological change). Long-lasting.\n"
  "- **Frictional**: short spells while people move between jobs.\n"
  "- **Seasonal**: demand for labour varies with the season (tourism, agriculture, construction in winter).\n"
  "- **Cyclical (demand-deficient)**: caused by a fall in AD in a recession.\n\n"
  "The **natural rate of unemployment** = structural + frictional + seasonal: the rate when the economy is at potential output.\n\n"
  "**Costs**: lost output (the economy inside its PPC), lower tax revenue and higher benefit spending, loss of income and skills, poverty, social problems and worse health, greater inequality."},
 {"id": "infl", "title": "Low and stable inflation", "body":
  "**Inflation** is a sustained increase in the **general price level**. **Deflation** is a sustained fall. **Disinflation** is a fall in the *rate* of inflation (prices still rise, but more slowly).\n\n"
  "It is measured with a **consumer price index (CPI)**: the cost of a fixed **basket** of goods and services bought by a typical household, weighted by how much households spend on each, compared with a base year (= 100). **Inflation rate = (CPI this year − CPI last year) ÷ CPI last year × 100.** In Kazakhstan the CPI is published by the Bureau of National Statistics, and the National Bank of Kazakhstan targets inflation.\n\n"
  "**Problems with the CPI**: the basket may not match every household's spending; quality improvements and new products are hard to include; consumers switch to cheaper substitutes.\n\n"
  "**Causes**:\n\n"
  "- **Demand-pull**: AD grows faster than the economy's capacity (AD shifts right near full employment).\n"
  "- **Cost-push**: rising costs (wages, energy, imported inputs after a currency depreciation) shift SRAS left.\n\n"
  "**Costs of inflation**: falling **purchasing power**, especially for people on fixed incomes; **uncertainty** that discourages investment; loss of **international competitiveness**; **redistribution** from savers and lenders to borrowers; menu and shoe-leather costs. **Costs of deflation**: consumers delay purchases, the real value of debt rises, falling profits and rising unemployment (a deflationary spiral)."},
 {"id": "growth", "title": "Economic growth", "body":
  "**Economic growth** is an increase in **real GDP** over time; **growth rate = % change in real GDP**. In the short run, growth can come from using spare capacity (AD rising, a movement towards the PPC); in the long run it needs **increases in potential output** (LRAS and the PPC shift out) through more and better resources and technology.\n\n"
  "**Consequences**: higher incomes and living standards, more tax revenue, lower unemployment; but possibly inflation, more inequality, environmental damage and resource depletion, and current-account deficits if imports rise faster than exports."},
 {"id": "dist", "title": "Other objectives", "body":
  "Governments also aim for an **equitable distribution of income** (3.4), **environmental sustainability**, and a **sustainable level of government debt** (3.6). Objectives can **conflict**: for example, faster growth may raise inflation; lower unemployment may come with higher inflation (the Phillips curve, HL)."},
 {"id": "hlcpi", "hl": True, "title": "HL: building a weighted price index", "body":
  "1. Choose a base year (= 100) and a basket. 2. For each item, find the price index (this year's price ÷ base-year price × 100). 3. Multiply each item's index by its **weight** (its share of household spending). 4. Add these up and divide by the sum of the weights: that is the CPI.\n\n"
  "Example (Hypothetical data): food has weight 0.5 and price index 110; transport weight 0.3, index 120; other weight 0.2, index 105. CPI = 0.5×110 + 0.3×120 + 0.2×105 = 55 + 36 + 21 = **112**: prices rose 12% since the base year."},
 {"id": "phil", "hl": True, "title": "HL: the Phillips curve", "body":
  "The **short-run Phillips curve (SRPC)** shows an inverse relationship between inflation and unemployment: when AD rises, unemployment falls but inflation rises.\n\n"
  "The **long-run Phillips curve (LRPC)** (monetarist view) is **vertical at the natural rate of unemployment**. If the government pushes unemployment below the natural rate by expanding AD, workers eventually expect higher inflation and demand higher wages; the SRPC shifts up, and unemployment returns to the natural rate with higher inflation. So there is **no long-run trade-off**; only supply-side policies can lower the natural rate.\n\n"
  "**Stagflation** in the 1970s (high inflation and high unemployment together) showed the short-run curve can shift, for example after oil-price shocks.",
  "diagrams": [pc_sr]},
]
t33 = [
 {"term": "Unemployment", "def": "When people who are willing and able to work and actively seeking work cannot find a job."},
 {"term": "Unemployment rate", "def": "The number of unemployed people as a percentage of the labour force."},
 {"term": "Labour force", "def": "All people of working age who are either employed or unemployed and looking for work."},
 {"term": "Structural unemployment", "def": "Unemployment caused by a mismatch between workers' skills or location and the jobs available."},
 {"term": "Frictional unemployment", "def": "Short-term unemployment while people move between jobs."},
 {"term": "Seasonal unemployment", "def": "Unemployment caused by seasonal changes in the demand for labour."},
 {"term": "Cyclical (demand-deficient) unemployment", "def": "Unemployment caused by a fall in aggregate demand during a downturn."},
 {"term": "Natural rate of unemployment", "def": "The rate of unemployment when the economy is at potential output: structural, frictional and seasonal unemployment."},
 {"term": "Hidden unemployment", "def": "Unemployed people not counted in official figures, such as discouraged workers."},
 {"term": "Inflation", "def": "A sustained increase in the general price level."},
 {"term": "Deflation", "def": "A sustained decrease in the general price level."},
 {"term": "Disinflation", "def": "A fall in the rate of inflation."},
 {"term": "Consumer price index (CPI)", "def": "A weighted index of the prices of a typical basket of goods and services bought by households."},
 {"term": "Demand-pull inflation", "def": "Inflation caused by aggregate demand growing faster than the economy's productive capacity."},
 {"term": "Cost-push inflation", "def": "Inflation caused by rising costs of production, shifting SRAS to the left."},
 {"term": "Economic growth", "def": "An increase in real GDP over time."},
 {"term": "Phillips curve", "def": "A curve showing the relationship between inflation and unemployment; downward sloping in the short run, vertical in the long run.", "hl": True},
]
i33 = [
 numeric("E-3.3-01", "In a country, {e} million people are employed and {u} million are unemployed and looking for work. Calculate the unemployment rate.",
   {"e": [5, 20, 0.5], "u": [0.3, 2, 0.1]}, answer="u/(e+u)*100", tol={"abs": 0.06}, unit="%", dp=1,
   solution="Labour force = {e} + {u} = {=e+u} million. Rate = {u} ÷ {=e+u} × 100 = **{=u/(e+u)*100|1}%**."),
 classify("E-3.3-02", "Which type of unemployment?", [("st", "Structural"), ("fr", "Frictional"), ("se", "Seasonal"), ("cy", "Cyclical")], [
   ("Coal miners lose their jobs when mines close and lack skills for new industries", "st", ""),
   ("A graduate spends two months looking for her first job", "fr", ""), ("Ski instructors out of work in summer", "se", ""),
   ("Factory workers laid off as demand falls in a recession", "cy", ""), ("Bank clerks replaced by mobile banking apps", "st", "Technological change.")]),
 numeric("E-3.3-03", "The CPI was {a} last year and {b} this year. Calculate the inflation rate.",
   {"a": [100, 140, 2], "r": [-2, 12, 0.5]}, derive={"b": "round(a*(1+r/100)*10)/10"}, answer="(round(a*(1+r/100)*10)/10 - a)/a*100", tol={"abs": 0.06}, unit="%", dp=1,
   solution="Inflation = ({=b|1} − {a}) ÷ {a} × 100 = **{=(b-a)/a*100|1}%**. A negative answer means deflation."),
 classify("E-3.3-04", "Demand-pull or cost-push inflation?", [("dp", "Demand-pull"), ("cp", "Cost-push")], [
   ("A large rise in government spending when the economy is near full employment", "dp", ""), ("World energy prices double", "cp", ""),
   ("The currency depreciates, raising the price of imported raw materials", "cp", ""), ("Very low interest rates fuel a consumer spending boom", "dp", ""),
   ("Strong trade unions win large wage rises above productivity growth", "cp", "")]),
 multi("E-3.3-05", "Who tends to lose from unexpected inflation? Choose all that apply.", [
   ("Pensioners on fixed incomes", True, "Their purchasing power falls."), ("Savers earning low interest", True, "Real value of savings falls."),
   ("Borrowers with fixed-rate loans", False, "They gain: the real value of their debt falls."), ("Exporters in a country with higher inflation than its rivals", True, "They become less competitive."),
   ("Lenders", True, "They are repaid in money worth less.")]),
 mcq("E-3.3-06", "Why can deflation be harmful?", [
   ("Consumers delay purchases expecting lower prices, so AD falls further and unemployment rises", True, "A deflationary spiral; debts also become heavier in real terms."),
   ("Because goods become cheaper for everyone with no other effects", False, "There are effects on spending and debt."), ("Because it raises exports", False, "That would be a benefit."),
   ("Because it always causes inflation later", False, "No.")]),
 numeric("E-3.3-07", "A basket has two items. Food: weight {w}, price index {f}. Other goods: weight {=1-w|2}, price index {o}. Calculate the weighted price index.",
   {"w": [0.3, 0.7, 0.1], "f": [100, 130, 2], "o": [100, 130, 2]}, answer="w*f + (1-w)*o", tol={"abs": 0.06}, dp=1, hl=True,
   solution="CPI = {w} × {f} + {=1-w|2} × {o} = **{=w*f+(1-w)*o|1}**."),
 mcq("E-3.3-08", "According to the long-run Phillips curve (monetarist view):", [
   ("There is no long-run trade-off: unemployment returns to the natural rate whatever the inflation rate", True, "The LRPC is vertical at the natural rate."),
   ("Higher inflation permanently lowers unemployment", False, "Only in the short run."), ("Inflation and unemployment always rise together", False, "Not a rule."),
   ("The natural rate can be reduced by raising AD", False, "Only supply-side policies lower it.")], hl=True),
 mcq("E-3.3-09", "Which is an example of a conflict between macroeconomic objectives?", [
   ("Rapid growth that lowers unemployment but raises inflation", True, "AD near capacity bids up prices."),
   ("Lower inflation and stable prices", False, "These are the same objective."), ("Higher growth and higher tax revenue", False, "These go together."),
   ("Lower unemployment and higher incomes", False, "These go together.")]),
]
e33 = [
 exam_written("E-3.3-P1a", "P1", "p1a", 10, "Paper 1 (a): the costs of unemployment",
   "Explain two types of unemployment and their costs to the economy. [10]",
   ["unemployment", "structural", "cyclical|demand-deficient", "frictional|seasonal", "labour force", "output|PPC|potential", "tax revenue|benefits", "skills"],
   [check("def", "I define unemployment."), check("types", "I explain two types with their causes (e.g. structural and cyclical)."),
    check("diag", "I use a diagram (AD/AS with a deflationary gap, or a PPC with a point inside it)."),
    check("costs", "I explain at least two costs to the economy (lost output, fiscal cost, social costs) with a chain.")],
   "**Unemployment** exists when people who are willing and able to work and are actively looking for a job cannot find one.\n\n"
   "**Cyclical (demand-deficient) unemployment** is caused by a fall in aggregate demand. If AD shifts left in a recession, equilibrium real GDP falls below potential output and a deflationary gap opens: firms produce less, so they need fewer workers.\n\n"
   "**Structural unemployment** results from a mismatch between the skills or location of workers and the jobs available, for example when an industry declines or technology replaces certain jobs. It can last a long time because workers must retrain or move.\n\n"
   "The costs to the economy are significant. First, unemployment means **lost output**: the economy produces at a point inside its production possibilities curve, so goods and services that could have been produced are lost forever. Second, there is a **fiscal cost**: the government collects less income tax and VAT while spending more on unemployment benefits, which may raise the budget deficit or force cuts elsewhere. Third, long periods of unemployment cause a **loss of skills**, making workers less employable and reducing the economy's potential output in the future. There are also social costs, such as poverty, worse health and greater income inequality.",
   diagram=True, defineTerm="unemployment"),
 {"id": "E-3.3-P2", "paper": "P2", "marks": 15, "marksLabel": "Paper 2 style · parts (a)–(c) · 15 marks", "minutes": 30,
  "title": "Paper 2: inflation in Country K",
  "instructions": "Read the text and data, then answer every part.",
  "data": {"hypothetical": True, "note": "Hypothetical data written for practice.",
   "texts": [{"id": "Text A", "body": "1. Inflation in Country K rose sharply last year. Economists blamed two forces. A sharp **depreciation** of the currency raised the price of imported goods and inputs, while large increases in public-sector wages and pensions boosted consumer spending.\n\n2. The central bank raised its policy interest rate. Low-income households, who spend most of their income on food, said their living standards had fallen."}],
   "tables": [{"title": "Table 1. Consumer price index (base year = 100)", "head": ["Year", "CPI"], "rows": [["Year 1", "100.0"], ["Year 2", "104.0"], ["Year 3", "113.4"]]}]},
  "parts": [
   {"id": "a", "label": "(a)", "marks": 2, "kind": "numeric", "unit": "%", "prompt": "Using Table 1, calculate the rate of inflation in Year 3.", "answer": 9.04, "tol": 0.06,
    "working": "(113.4 − 104.0) ÷ 104.0 × 100 = **9.0%** (to 1 decimal place)."},
   {"id": "b", "label": "(b)", "marks": 4, "kind": "p2diag", "diagram": True, "minWords": 60,
    "prompt": "Using an AD/AS diagram, explain how the depreciation of the currency could cause inflation (Text A, paragraph 1).",
    "keyTerms": ["depreciation", "imported|imports", "costs", "SRAS|short-run aggregate supply", "price level", "cost-push"],
    "checklist": [check("diag", "My diagram shows SRAS shifting left, with PL1 → PL2 and Y1 → Y2."), check("chain", "I explain: depreciation → imported inputs dearer → costs rise → SRAS left → price level rises (cost-push).")],
    "model": "A **depreciation** makes imports more expensive in the domestic currency. Firms that use imported inputs face higher costs of production, so SRAS shifts left from SRAS1 to SRAS2. In the diagram, the price level rises from PL1 to PL2 while real output falls from Y1 to Y2. This is **cost-push inflation**."},
   {"id": "c", "label": "(c)", "marks": 9, "kind": "p2eval", "minWords": 250, "minutes": 15,
    "prompt": "Using information from the text/data and your knowledge of economics, discuss the consequences of high inflation for Country K's economy.",
    "keyTerms": ["purchasing power", "fixed income|low-income|pensions", "savers|borrowers|redistribut", "uncertainty|investment", "competitiveness|exports", "interest rate", "however|on the other hand", "overall|in conclusion"],
    "checklist": [check("text", "I use the text: depreciation, wage and pension rises, food spending of low-income households, the interest-rate rise."),
                  check("data", "I use the data: inflation rose from 4% to about 9%."),
                  check("stake", "I discuss different stakeholders: low-income households, savers, borrowers, firms, exporters, government."),
                  check("eval", "I weigh: severity, whether wages keep up, short vs long run, the cost of the interest-rate response."),
                  check("judge", "I end with a justified judgement.")],
    "model": "Inflation in Country K more than doubled, from 4.0% in Year 2 to about 9.0% in Year 3 (Table 1). The consequences depend on who is affected and on how long high inflation lasts.\n\n"
     "**Purchasing power and equity.** Rising prices reduce the real value of incomes that do not keep up. Low-income households spend most of their income on food (paragraph 2), so if food prices rose quickly their standard of living fell most: inflation makes the distribution of income less equal. Public-sector workers and pensioners whose pay was raised were partly protected, but private-sector workers on fixed contracts were not.\n\n"
     "**Savers and borrowers.** Unless interest rates rise as fast as inflation, savers lose because the real value of their deposits falls, while borrowers gain because the real value of their debts falls. This redistributes wealth from savers to borrowers.\n\n"
     "**Investment and growth.** High and unstable inflation creates uncertainty about future costs and prices, so firms may postpone investment. The central bank's rise in interest rates adds to this by making borrowing more expensive, which may slow growth and raise unemployment in the short run.\n\n"
     "**International competitiveness.** If Country K's inflation is higher than that of its trading partners, its exports become less competitive. However, the depreciation has made exports cheaper in foreign currency, which may offset this for some time.\n\n"
     "**Evaluation.** Inflation of 9% is a serious problem but not hyperinflation. If the interest-rate rise and the end of the one-off depreciation effect bring inflation down quickly, the long-term damage may be limited. If, instead, workers come to expect high inflation and demand higher wages, a wage-price spiral could make it persistent and harder to reduce.\n\n"
     "Overall, the most serious consequence in the short run is the fall in the living standards of low-income households, and the government may need targeted support for them while the central bank brings inflation back down."}]},
]

save({"id": "E-3.1", "intro": "How economic activity is measured (GDP, GNI, real and per capita), the business cycle, and what GDP does and does not tell us about well-being.",
      "misconception": {"wrong": "If nominal GDP rises, the economy produced more.", "right": "Nominal GDP can rise just because prices rose. Only real GDP, adjusted for inflation, shows whether output grew."},
      "notes": n31, "keyTerms": t31, "items": i31, "exam": e31})
save({"id": "E-3.2", "intro": "The AD/AS model: what drives total spending and production, short-run and long-run equilibrium, output gaps, and (HL) the multiplier.",
      "misconception": {"wrong": "A fall in the price level shifts the AD curve.", "right": "A change in the price level is a movement along AD. AD shifts only when a component of spending (C, I, G, X − M) changes for another reason."},
      "notes": n32, "keyTerms": t32, "items": i32, "exam": e32})
save({"id": "E-3.3", "intro": "The main macroeconomic objectives: low unemployment, low and stable inflation and economic growth, how they are measured, their causes and costs, and (HL) the Phillips curve.",
      "misconception": {"wrong": "Falling inflation means prices are falling.", "right": "Falling inflation (disinflation) means prices are still rising, only more slowly. Falling prices is deflation."},
      "notes": n33, "keyTerms": t33, "items": i33, "exam": e33})
