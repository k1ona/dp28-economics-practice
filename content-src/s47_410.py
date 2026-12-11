import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from common import *

# ---------- 4.7
n47 = [
 {"id": "def", "title": "Sustainable development", "body":
  "**Sustainable development** is development that meets the needs of the present without compromising the ability of future generations to meet their own needs (Brundtland Report, 1987). It has **economic, social and environmental** dimensions.\n\n"
  "**Economic development** is broader than economic growth: it means improvements in living standards, health, education, freedom and choice, and a reduction in poverty and inequality. Growth can happen without development (if gains go to a few, or the environment is destroyed) and development can improve with slow growth."},
 {"id": "sdg", "title": "The UN Sustainable Development Goals (SDGs)", "body":
  "In 2015 the United Nations adopted **17 Sustainable Development Goals** with targets for 2030, including: no poverty; zero hunger; good health and well-being; quality education; gender equality; clean water and sanitation; affordable and clean energy; decent work and economic growth; industry, innovation and infrastructure; reduced inequalities; sustainable cities; responsible consumption and production; climate action; life below water; life on land; peace, justice and strong institutions; partnerships for the goals.\n\n"
  "Links: poverty and environmental damage reinforce each other: poor households may over-use common resources (forests, soil, water) because they have few alternatives, while environmental damage (drought, desertification) deepens poverty. In Central Asia, the drying of the Aral Sea is a well-known example of unsustainable resource use."},
]
t47 = [
 {"term": "Sustainable development", "def": "Development that meets the needs of the present without compromising the ability of future generations to meet their own needs."},
 {"term": "Economic development", "def": "A broad improvement in living standards, including health, education, freedom and reduced poverty and inequality."},
 {"term": "Sustainable Development Goals (SDGs)", "def": "The 17 goals adopted by the United Nations in 2015, with targets for 2030."},
]
i47 = [
 mcq("E-4.7-01", "Which best describes the difference between economic growth and economic development?", [
   ("Growth is an increase in real GDP; development is a broader improvement in well-being", True, ""), ("They are the same", False, ""),
   ("Development is only about higher incomes", False, ""), ("Growth always means development", False, "Growth can occur without development.")]),
 multi("E-4.7-02", "Which are among the UN Sustainable Development Goals? Choose all that apply.", [
   ("Quality education", True, ""), ("Climate action", True, ""), ("Gender equality", True, ""), ("Maximise GDP growth whatever the environmental cost", False, "")]),
 mcq("E-4.7-03", "Why can poverty lead to environmental damage?", [
   ("Poor households with few alternatives may over-use common resources like forests and soil", True, ""),
   ("Poor households always pollute more than rich ones", False, "Rich households usually have larger footprints."),
   ("Because poverty raises GDP", False, ""), ("It cannot", False, "")]),
]
e47 = [exam_written("E-4.7-SQ", "P1", "short", 4, "Short answer: sustainable development",
   "Explain the difference between economic growth and sustainable development. [4]",
   ["economic growth", "real GDP", "sustainable development", "future generations", "environment"],
   [check("g", "I define growth (increase in real GDP)."), check("s", "I define sustainable development (future generations)."), check("d", "I explain how growth can be unsustainable.")],
   "**Economic growth** is an increase in a country's real GDP over time. **Sustainable development** is development that meets present needs without compromising the ability of future generations to meet theirs; it includes social and environmental dimensions as well as income. Growth based on depleting resources or polluting the environment raises GDP today but reduces the resources available to future generations, so it is not sustainable development.")]

# ---------- 4.8
n48 = [
 {"id": "single", "title": "Single indicators", "body":
  "- **GDP per capita** and **GNI per capita** at **PPP**: average income, adjusted for the cost of living. GNI is often better for countries where foreign firms send large profits home.\n"
  "- **Health**: life expectancy at birth, infant mortality, maternal mortality.\n"
  "- **Education**: mean and expected years of schooling, literacy rates.\n"
  "- Others: access to clean water and sanitation, electricity, internet; share of the labour force in agriculture; energy use.\n\n"
  "Single indicators capture one dimension only."},
 {"id": "comp", "title": "Composite indicators", "body":
  "- **Human Development Index (HDI)** (UNDP): combines **health** (life expectancy), **education** (mean and expected years of schooling) and **standard of living** (GNI per capita, PPP) into a value between 0 and 1. Recent UNDP Human Development Reports place Kazakhstan in the 'very high human development' group (check the latest report for its current rank).\n"
  "- **Inequality-adjusted HDI (IHDI)**: lowers the HDI to account for inequality in each dimension.\n"
  "- **Gender Inequality Index (GII)**: reproductive health, empowerment and labour-market participation.\n"
  "- **Multidimensional Poverty Index (MPI)**: deprivations in health, education and living standards.\n"
  "- **Happy Planet Index**, **OECD Better Life Index**, **World Happiness Report** scores.\n\n"
  "Comparing indicators is informative: a country whose GNI per capita rank is much higher than its HDI rank (often oil exporters) turns income into health and education less effectively than countries where the HDI rank is higher than the income rank."},
 {"id": "limits", "title": "Strengths and limitations", "body":
  "**Strengths**: composite indicators capture more than income; they allow comparisons across countries and over time.\n\n"
  "**Limitations**: the choice of dimensions and weights is a value judgement; averages hide inequality (hence the IHDI); data quality differs between countries; they leave out freedom, the environment and the informal economy."},
]
t48 = [
 {"term": "Human Development Index (HDI)", "def": "A composite index of development combining life expectancy, education (years of schooling) and GNI per capita (PPP)."},
 {"term": "Inequality-adjusted HDI (IHDI)", "def": "The HDI adjusted for inequality in the distribution of each dimension across the population."},
 {"term": "Gender Inequality Index (GII)", "def": "A composite index measuring gender inequality in reproductive health, empowerment and labour-market participation."},
 {"term": "Composite indicator", "def": "A measure that combines several indicators into a single number."},
 {"term": "Life expectancy", "def": "The average number of years a person born in a given year is expected to live."},
]
i48 = [
 classify("E-4.8-01", "Single or composite indicator?", [("s", "Single"), ("c", "Composite")], [
   ("GNI per capita (PPP)", "s", ""), ("Human Development Index", "c", ""), ("Infant mortality rate", "s", ""), ("Multidimensional Poverty Index", "c", ""), ("Gender Inequality Index", "c", "")]),
 multi("E-4.8-02", "Which dimensions does the HDI include? Choose all that apply.", [
   ("Health (life expectancy)", True, ""), ("Education (years of schooling)", True, ""), ("Standard of living (GNI per capita, PPP)", True, ""), ("Carbon emissions", False, "")]),
 mcq("E-4.8-03", "A country's GNI per capita rank is much higher than its HDI rank. This suggests:", [
   ("It converts income into health and education less effectively than countries with similar incomes", True, ""),
   ("It has very low incomes", False, ""), ("Its HDI is miscalculated", False, ""), ("Its people are healthier than average for its income", False, "That would mean the opposite gap.")]),
 mcq("E-4.8-04", "Why was the inequality-adjusted HDI introduced?", [
   ("Because averages hide how unequally health, education and income are distributed", True, ""), ("Because the HDI ignores income", False, ""),
   ("To measure gender gaps only", False, "That is the GII."), ("To replace GDP", False, "")]),
]
e48 = [exam_written("E-4.8-P1a", "P1", "p1a", 10, "Paper 1 (a): measuring development",
   "Explain why composite indicators such as the HDI may give a better picture of economic development than GDP per capita. [10]",
   ["Human Development Index|HDI", "GDP per capita|GNI per capita", "life expectancy", "education|schooling", "composite", "PPP", "inequality|IHDI", "development"],
   [check("def", "I define economic development and the HDI."), check("gdp", "I explain the limits of GDP per capita as a measure of development."),
    check("hdi", "I explain how the HDI's dimensions address these."), check("lim", "I note a limitation of the HDI (weights, averages) and the IHDI.")],
   "**Economic development** is a broad improvement in living standards, including health, education, freedom and the reduction of poverty. **GDP per capita** measures average output, and therefore income, per person. It shows one dimension of development but leaves out others.\n\n"
   "Two countries with similar GDP per capita can have very different life expectancy and education levels if income is spent differently or distributed unequally. GDP per capita also ignores whether people can read, how long they live and whether children attend school.\n\n"
   "The **Human Development Index (HDI)** combines three dimensions: a long and healthy life (life expectancy at birth), knowledge (mean and expected years of schooling) and a decent standard of living (GNI per capita at PPP). Because it includes health and education outcomes, it captures whether income is being converted into well-being. Comparing a country's HDI rank with its GNI rank shows this: some resource-rich countries rank much lower on the HDI than on income.\n\n"
   "Composite indicators have limits too: the weights given to each dimension are a value judgement, and as averages they hide inequality. The inequality-adjusted HDI and the Multidimensional Poverty Index partly address this. Even so, they give a more complete picture of development than GDP per capita alone.",
   defineTerm="Human Development Index")]

# ---------- 4.9
n49 = [
 {"id": "barriers", "title": "Barriers to economic growth and development", "body":
  "- **Poverty traps (cycles)**: low income → low saving and investment → low productivity → low income. Poor health and education keep the cycle going.\n"
  "- **Lack of human capital**: low levels of education and health.\n"
  "- **Lack of physical capital and infrastructure**: roads, power, water, internet.\n"
  "- **Weak institutions**: corruption, poor rule of law, insecure **property rights**, weak tax systems, political instability.\n"
  "- **Lack of access to credit** and banking (financial exclusion).\n"
  "- **Dependence on primary commodities**: volatile prices and export earnings; the **'resource curse'** (Dutch disease, corruption, conflict) can hold back other sectors.\n"
  "- **Geography**: landlocked countries face high transport costs (Kazakhstan is the world's largest landlocked country); climate and disease.\n"
  "- **High indebtedness**: debt service payments use up revenue needed for health and education.\n"
  "- **Inequality**, including **gender inequality**: excluding women from education and work wastes human capital.\n"
  "- **Informal economy**: low productivity, no social protection, little tax revenue.\n"
  "- **Unfair trade rules** and protection in rich countries; **capital flight**; **brain drain**."},
 {"id": "dutch", "title": "Commodity dependence and the 'resource curse'", "body":
  "Countries rich in oil or minerals can grow slower than expected. **Dutch disease**: a resource boom raises the exchange rate, making manufacturing and agriculture less competitive. Volatile commodity prices make government revenue and growth unstable. Resource wealth may also encourage corruption and rent-seeking.\n\n"
  "Kazakhstan's responses include saving oil revenue in the **National Fund** (to smooth spending and avoid Dutch disease) and programmes to diversify the economy. Whether these have succeeded is a good topic for evaluation."},
]
t49 = [
 {"term": "Poverty trap (cycle)", "def": "A self-reinforcing situation in which low income leads to low saving, investment and productivity, keeping income low."},
 {"term": "Institutions", "def": "The formal and informal rules and organisations of a society, such as legal systems, property rights and government."},
 {"term": "Property rights", "def": "Legally enforceable rights to own, use and sell assets."},
 {"term": "Resource curse", "def": "The tendency of some countries rich in natural resources to have slower growth and development than expected."},
 {"term": "Dutch disease", "def": "The decline of other export industries when a resource boom causes the currency to appreciate."},
 {"term": "Capital flight", "def": "The large-scale movement of money out of a country, often because of instability."},
 {"term": "Brain drain", "def": "The emigration of highly educated and skilled people."},
 {"term": "Informal economy", "def": "Economic activity that is not registered with or taxed by the government."},
]
i49 = [
 classify("E-4.9-01", "Which kind of barrier is each?", [("ec", "Economic"), ("in", "Institutional"), ("so", "Social / geographic")], [
   ("Widespread corruption in public procurement", "in", ""), ("Over-dependence on oil exports", "ec", ""), ("Being landlocked, far from sea ports", "so", ""),
   ("Insecure property rights for farmers", "in", ""), ("High debt service payments", "ec", ""), ("Girls leaving school early", "so", "")]),
 mcq("E-4.9-02", "Which describes a poverty trap?", [
   ("Low income → low saving → low investment → low productivity → low income", True, ""), ("High income → more saving → growth", False, ""),
   ("A tax on the poor", False, ""), ("A fall in commodity prices", False, "")]),
 mcq("E-4.9-03", "How can a resource boom harm other export industries (Dutch disease)?", [
   ("Resource exports cause the currency to appreciate, making other exports less competitive", True, ""), ("Resource booms lower wages everywhere", False, ""),
   ("Resource exports reduce the exchange rate", False, ""), ("They do not affect other industries", False, "")]),
 multi("E-4.9-04", "Why is dependence on primary commodities a barrier to development? Choose all that apply.", [
   ("Volatile prices make export earnings and government revenue unstable", True, ""), ("Low income elasticity of demand for many commodities limits demand growth", True, ""),
   ("Commodities always have rising prices", False, ""), ("Risk of Dutch disease and corruption", True, "")]),
]
e49 = [exam_written("E-4.9-P1b", "P1", "p1b", 15, "Paper 1 (b): barriers to development",
   "Using real-world examples, evaluate the view that weak institutions are the most important barrier to economic development. [15]",
   ["institutions", "corruption", "property rights", "rule of law", "human capital", "poverty trap", "commodit|resource curse", "infrastructure", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define economic development and institutions."), check("inst", "I explain how weak institutions hold back investment, tax revenue and human capital."),
    check("other", "I explain at least two other barriers (poverty traps, commodity dependence, geography, debt, gender)."),
    check("ex", "I use real examples."), check("eval", "I weigh which barrier is most important and how they interact."), check("judge", "I reach a justified conclusion.")],
   "**Economic development** is a broad improvement in living standards, including income, health, education and freedom. **Institutions** are the rules and organisations that shape economic activity, such as the legal system, property rights and the quality of government.\n\n"
   "**Why institutions matter.** Where property rights are insecure and corruption is common, entrepreneurs and foreign investors fear that their assets or profits will be taken, so investment falls. Corruption diverts public money from schools, hospitals and infrastructure, and weak tax systems mean the state cannot fund them. Political instability raises risk further. Many economists argue that the large gaps in income between countries with similar geography (for example, North and South Korea) are explained mainly by institutions.\n\n"
   "**Other barriers.** First, **poverty traps**: low incomes mean low saving and investment, and poor health and education keep productivity low. Second, **dependence on primary commodities** exposes countries to volatile prices and can lead to Dutch disease; oil-exporting countries such as Kazakhstan have tried to manage this with sovereign wealth funds and diversification programmes. Third, **geography**: landlocked countries face high transport costs, and tropical diseases and droughts damage health and farming. Fourth, high **debt** and **gender inequality** waste resources and human capital.\n\n"
   "**Evaluation.** The barriers interact: commodity wealth can weaken institutions (the resource curse), and weak institutions make poverty traps harder to escape. However, institutions appear especially important because good institutions make it possible to overcome other barriers: well-governed resource-rich countries have turned resource wealth into development, while poorly governed ones have not. On the other hand, institutions change slowly and are partly a result of development, so for the poorest countries breaking the poverty trap through health, education and infrastructure may be the more urgent priority.\n\n"
   "**In conclusion**, weak institutions are arguably the most fundamental barrier, because they determine whether other resources are used productively, but their importance relative to other barriers differs from country to country.",
   defineTerm="institutions")]

# ---------- 4.10
n410 = [
 {"id": "trade", "title": "Trade-related strategies", "body":
  "- **Import substitution** (inward-oriented): protect domestic industries with tariffs and quotas so they replace imports. Can build new industries, but often leads to inefficient firms and lost export opportunities.\n"
  "- **Export promotion** (outward-oriented): support industries that can export, through infrastructure, exchange-rate policy, special economic zones; the strategy of the East Asian 'tigers'. Depends on access to foreign markets.\n"
  "- **Export diversification**: moving beyond a few primary commodities into manufacturing and services.\n"
  "- **Trade liberalisation** and joining trading blocs and the WTO.\n"
  "- **Fair trade** schemes for some commodity producers."},
 {"id": "fdi", "title": "Foreign direct investment (FDI) and multinational corporations (MNCs)", "body":
  "**FDI** is long-term investment by a firm from one country in productive assets in another (building a factory, buying a controlling stake). It is undertaken by **MNCs**.\n\n"
  "**Benefits**: capital, jobs, technology and skills transfer, tax revenue, export earnings, infrastructure. Kazakhstan has attracted large FDI flows, mostly into oil, gas and mining.\n\n"
  "**Costs**: profits repatriated abroad (so GNI < GDP); few links to the local economy if concentrated in extraction; tax concessions reduce revenue; environmental damage; MNCs' bargaining power over governments; possible exploitation of workers."},
 {"id": "aid", "title": "Aid and multilateral assistance", "body":
  "- **Official development assistance (ODA)**: grants and concessional loans from governments (bilateral) or international organisations (multilateral). **Humanitarian aid**: emergency food, medical aid. **Development aid**: projects, programmes, budget support. Aid from NGOs.\n"
  "- **Tied aid** must be spent on goods from the donor country, reducing its value.\n"
  "- **Multilateral lending**: the **World Bank** (long-term development loans and projects) and the **International Monetary Fund (IMF)** (short-term loans for balance-of-payments crises, often with conditions).\n\n"
  "**Evaluation**: aid can fund health, education and infrastructure and break poverty traps, but may be stolen, create dependency, be tied, or support donors' political goals. IMF conditionality has been criticised for requiring austerity."},
 {"id": "other", "title": "Other strategies", "body":
  "- **Investment in human capital**: education, health, nutrition, especially for girls and women.\n"
  "- **Empowering women**: better access to education, credit, land rights and jobs.\n"
  "- **Microfinance**: small loans to low-income people, mostly women, without collateral. It can support small businesses, but interest rates can be high and its effect on poverty is debated.\n"
  "- **Good governance**: tackling corruption, secure property rights, rule of law.\n"
  "- **Debt relief** for heavily indebted countries, freeing money for development.\n"
  "- **Infrastructure** and **appropriate technology**.\n"
  "- **Sovereign wealth funds** and diversification for resource-rich economies (Kazakhstan's National Fund).\n"
  "- **Targeted social programmes**: conditional cash transfers (payments to poor families on condition that children attend school and health check-ups).\n\n"
  "**Market-oriented vs interventionist**: in practice, successful countries have combined markets with active government investment in people and infrastructure."},
]
t410 = [
 {"term": "Import substitution", "def": "A strategy of protecting domestic industries so that they replace imported goods."},
 {"term": "Export promotion", "def": "A strategy of growth based on expanding exports, often of manufactured goods."},
 {"term": "Diversification", "def": "Expanding the range of goods and services a country produces and exports."},
 {"term": "Multinational corporation (MNC)", "def": "A firm that owns or controls production in more than one country."},
 {"term": "Official development assistance (ODA)", "def": "Aid given by governments or international organisations to developing countries on concessional terms."},
 {"term": "Tied aid", "def": "Aid that must be spent on goods and services from the donor country."},
 {"term": "Humanitarian aid", "def": "Emergency assistance such as food, shelter and medical care after disasters or conflicts."},
 {"term": "World Bank", "def": "A multilateral institution that provides long-term loans and grants for development projects."},
 {"term": "International Monetary Fund (IMF)", "def": "A multilateral institution that provides short-term loans to countries with balance-of-payments problems, often with conditions."},
 {"term": "Microfinance", "def": "Small loans and other financial services for people who lack access to traditional banking."},
 {"term": "Conditional cash transfer", "def": "A payment to low-income families on condition that they meet requirements such as school attendance."},
 {"term": "Debt relief", "def": "Cancelling or reducing part of a country's foreign debt."},
]
i410 = [
 classify("E-4.10-01", "Import substitution or export promotion?", [("is", "Import substitution"), ("ep", "Export promotion")], [
   ("High tariffs to help a domestic car industry replace imports", "is", ""), ("Special economic zones with low taxes for exporting firms", "ep", ""),
   ("Quotas on imported consumer goods", "is", ""), ("Government support for firms to enter foreign markets", "ep", "")]),
 multi("E-4.10-02", "Which are possible costs of FDI for a host country? Choose all that apply.", [
   ("Profits sent back to the MNC's home country", True, ""), ("Few links to local suppliers if it is concentrated in extraction", True, ""),
   ("Tax concessions that reduce government revenue", True, ""), ("Guaranteed technology transfer in every case", False, "Not guaranteed.")]),
 mcq("E-4.10-03", "Tied aid is aid that:", [
   ("Must be spent on goods and services from the donor country", True, ""), ("Is given only after a disaster", False, "That is humanitarian aid."),
   ("Comes from the IMF", False, ""), ("Never has to be repaid", False, "That is a grant.")]),
 match("E-4.10-04", "Match the institution or tool with its main role.", [
   ("IMF", "Short-term loans for balance-of-payments problems"), ("World Bank", "Long-term development loans and projects"),
   ("Microfinance", "Small loans to people without access to banks"), ("Conditional cash transfer", "Payments if children attend school and health checks")]),
 mcq("E-4.10-05", "Why is empowering women often seen as an effective development strategy?", [
   ("It raises human capital and labour-force participation, and improves children's health and education", True, ""),
   ("It reduces the size of the labour force", False, ""), ("It lowers GDP", False, ""), ("It has no economic effects", False, "")]),
]
e410 = [exam_written("E-4.10-P1b", "P1", "p1b", 15, "Paper 1 (b): FDI as a development strategy",
   "Using real-world examples, evaluate the role of foreign direct investment in promoting economic growth and development. [15]",
   ["foreign direct investment|FDI", "multinational|MNC", "capital", "technology|skills", "employment|jobs", "repatriat|profits", "GNI|GDP", "linkages|local", "environment", "however|on the other hand", "in conclusion|overall"],
   [check("def", "I define FDI, growth and development."), check("ben", "I explain at least two benefits with chains."), check("cost", "I explain at least two costs."),
    check("ex", "I use real examples (e.g. FDI in Kazakhstan's oil sector, Tengiz)."), check("eval", "I weigh: sector, linkages, institutions, tax terms, growth vs development."), check("judge", "Justified conclusion.")],
   "**Foreign direct investment (FDI)** is long-term investment by a firm, usually a multinational corporation (MNC), in productive assets in another country. **Economic growth** is an increase in real GDP; **economic development** is a broader improvement in living standards.\n\n"
   "**Benefits.** FDI brings **capital** that may not be available from domestic saving, helping to break a poverty trap. MNCs create **jobs**, pay taxes and royalties, and bring **technology and management skills**, which can spread to local firms through training and supply chains. FDI can raise **exports** and foreign-exchange earnings. Kazakhstan's oil and gas sector, including large projects such as Tengiz and Kashagan developed with foreign partners, has been the main destination of FDI into the country and a major source of growth and government revenue. [Add verified figures from the National Bank of Kazakhstan.]\n\n"
   "**Costs.** Much of the income may leave the country as **repatriated profits**, so GNI grows less than GDP. Extractive FDI is capital-intensive and creates relatively few jobs, with weak **linkages** to the rest of the economy, so it may deepen commodity dependence rather than diversify. Tax concessions offered to attract MNCs reduce revenue for health and education. Environmental damage and the bargaining power of large MNCs over governments are further concerns.\n\n"
   "**Evaluation.** The effect of FDI depends on the **sector** (manufacturing and services FDI usually creates more jobs and linkages than extraction), on **institutions** and contract terms (the share of revenue the state captures and how it is spent), and on whether the country invests in the skills needed to absorb technology. FDI is more likely to promote **growth** than **development**, unless the revenue is used for health, education and infrastructure.\n\n"
   "**In conclusion**, FDI can make an important contribution to growth, as Kazakhstan's experience shows, but it promotes development only when governments capture a fair share of the revenue, use it well and encourage FDI in sectors with strong local linkages.",
   defineTerm="FDI")]

save({"id": "E-4.7", "intro": "What sustainable development means, the UN SDGs, and the links between poverty and the environment.",
      "misconception": {"wrong": "Economic growth and economic development are the same.", "right": "Growth is a rise in real GDP; development is a broader improvement in well-being, which growth may or may not bring."},
      "notes": n47, "keyTerms": t47, "items": i47, "exam": e47})
save({"id": "E-4.8", "intro": "Single and composite indicators of development (GNI per capita, HDI, IHDI, GII, MPI) and their limits.",
      "misconception": {"wrong": "The country with the highest GDP per capita is the most developed.", "right": "Development has several dimensions; composite indicators such as the HDI can rank countries differently from income alone."},
      "notes": n48, "keyTerms": t48, "items": i48, "exam": e48})
save({"id": "E-4.9", "intro": "Economic, institutional, social and geographic barriers to growth and development, including the resource curse.",
      "misconception": {"wrong": "Natural resources always make a country richer and more developed.", "right": "Without good institutions, resource wealth can lead to Dutch disease, volatility and corruption: the resource curse."},
      "notes": n49, "keyTerms": t49, "items": i49, "exam": e49})
save({"id": "E-4.10", "intro": "Strategies for growth and development: trade strategies, FDI, aid, multilateral lending, human capital, women's empowerment, microfinance and good governance.",
      "misconception": {"wrong": "More foreign aid always leads to more development.", "right": "Aid's effect depends on how it is used, whether it is tied, and on institutions; it can help or create dependency."},
      "notes": n410, "keyTerms": t410, "items": i410, "exam": e410})
