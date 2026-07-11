import json
import os

SUBJECTS = ['数学', '英语', '物理', '语文', '化学', '生物', '历史', '地理', '政治', '专业课', '其他']

train_data = []

math_samples = [
    {"text": "已知函数 f(x) = x^2 - 2x + 1，求 f(x) 的最小值。解：f(x) = (x-1)^2，当 x = 1 时，f(x) 取得最小值 0。", "label": "数学"},
    {"text": "解方程：x^2 - 5x + 6 = 0。因式分解得 (x-2)(x-3) = 0，所以 x = 2 或 x = 3。", "label": "数学"},
    {"text": "计算定积分 ∫₀¹ x² dx。原函数为 (1/3)x³，代入上下限得 1/3。", "label": "数学"},
    {"text": "求等差数列 2, 5, 8, 11, ... 的前10项和。公差 d = 3，首项 a₁ = 2，S₁₀ = 10×2 + 45×3 = 155。", "label": "数学"},
    {"text": "已知向量 a = (1, 2)，b = (3, 4)，求 a·b。点积 = 1×3 + 2×4 = 11。", "label": "数学"},
    {"text": "证明：对于任意正整数 n，1+2+3+...+n = n(n+1)/2。使用数学归纳法证明。", "label": "数学"},
    {"text": "求函数 y = sin(x) + cos(x) 的最大值。化简为 √2 sin(x+π/4)，最大值为 √2。", "label": "数学"},
    {"text": "已知矩阵 A = [[1,2],[3,4]]，求 A 的特征值。特征方程为 λ² - 5λ - 2 = 0。", "label": "数学"},
    {"text": "从10个球中随机抽取3个，求恰好抽到2个红球的概率。C(5,2)×C(5,1)/C(10,3)。", "label": "数学"},
    {"text": "求极限 lim(x→0) sin(x)/x。使用洛必达法则或泰勒展开，结果为 1。", "label": "数学"},
    {"text": "已知圆的方程 x² + y² = 4，求过点 (1, √3) 的切线方程。切线方程为 x + √3 y = 4。", "label": "数学"},
    {"text": "解不等式：2x - 3 > 5。移项得 2x > 8，所以 x > 4。", "label": "数学"},
    {"text": "求导：y = ln(x² + 1)。y' = 2x/(x² + 1)。", "label": "数学"},
    {"text": "已知三角形三边长为 3, 4, 5，求三角形面积。这是直角三角形，面积 = 3×4/2 = 6。", "label": "数学"},
    {"text": "求级数 1 + 1/2 + 1/4 + 1/8 + ... 的和。这是等比级数，和为 2。", "label": "数学"},
]

english_samples = [
    {"text": "Choose the correct answer: The book ____ on the table belongs to my sister. A) lying B) lies C) lay D) lain", "label": "英语"},
    {"text": "Translate the following sentence into English: 我每天早上六点起床。I get up at six o'clock every morning.", "label": "英语"},
    {"text": "Read the passage and answer the questions: Technology has changed our lives in many ways...", "label": "英语"},
    {"text": "Fill in the blank with the proper form: He suggested that we ____ (start) early the next morning.", "label": "英语"},
    {"text": "Correct the following sentence: She don't like to eat vegetables. → She doesn't like to eat vegetables.", "label": "英语"},
    {"text": "Write an essay about your favorite hobby. My favorite hobby is reading books...", "label": "英语"},
    {"text": "Complete the dialogue: A: What did you do yesterday? B: I ____ to the park with my friends.", "label": "英语"},
    {"text": "Identify the part of speech: 'beautiful' is an adjective.", "label": "英语"},
    {"text": "Change the sentence into passive voice: They built this bridge in 2010. → This bridge was built in 2010.", "label": "英语"},
    {"text": "Choose the best word: The weather is getting ____ and ____. A) cold, cold B) colder, colder", "label": "英语"},
    {"text": "Match the words with their definitions: 'accomplish' - to succeed in doing something.", "label": "英语"},
    {"text": "Listen to the conversation and choose the correct answer...", "label": "英语"},
    {"text": "Rewrite the sentence without changing its meaning: He is too young to drive. → He isn't old enough to drive.", "label": "英语"},
    {"text": "Choose the correct preposition: I'm looking forward ____ meeting you. A) to B) for C) at", "label": "英语"},
    {"text": "Fill in the blanks with articles: There is ____ book on ____ desk.", "label": "英语"},
]

physics_samples = [
    {"text": "一个质量为2kg的物体受到10N的力作用，求加速度。根据牛顿第二定律 F=ma，a = F/m = 5m/s²。", "label": "物理"},
    {"text": "将一个带正电的带电体A从远处移到一个不带电的导体B附近，导体B的电势将升高。", "label": "物理"},
    {"text": "光从空气射入水中，入射角为30°，求折射角。根据折射定律 n₁sinθ₁ = n₂sinθ₂。", "label": "物理"},
    {"text": "一个电阻为10Ω的导体，通过2A的电流，求两端电压。根据欧姆定律 U = IR = 20V。", "label": "物理"},
    {"text": "质量为1kg的物体从10m高处自由下落，求落地时的动能。动能 = mgh = 100J。", "label": "物理"},
    {"text": "一根弹簧的劲度系数为100N/m，压缩0.1m，求弹性势能。Ep = (1/2)kx² = 0.5J。", "label": "物理"},
    {"text": "两个点电荷相距1m，电量分别为+1C和-1C，求它们之间的库仑力。F = kq₁q₂/r²。", "label": "物理"},
    {"text": "一个单摆的摆长为1m，求周期。T = 2π√(l/g) ≈ 2s。", "label": "物理"},
    {"text": "一台电动机的功率为1000W，工作1小时，求消耗的电能。W = Pt = 1kWh。", "label": "物理"},
    {"text": "声音在空气中的传播速度为340m/s，一个人听到回声需要0.2秒，求距离障碍物的距离。", "label": "物理"},
    {"text": "一个物体做匀速圆周运动，速度为10m/s，半径为2m，求向心加速度。a = v²/r = 50m/s²。", "label": "物理"},
    {"text": "一根导线在匀强磁场中运动，切割磁感线产生感应电动势。ε = Blv。", "label": "物理"},
    {"text": "水的比热容为4200J/(kg·°C)，将2kg水从20°C加热到100°C，需要多少热量。", "label": "物理"},
    {"text": "一列火车以30m/s的速度行驶，司机看到前方障碍物后紧急刹车，加速度为-5m/s²，求刹车距离。", "label": "物理"},
    {"text": "两块平行金属板间距为0.1m，电势差为100V，求电场强度。E = U/d = 1000V/m。", "label": "物理"},
]

chinese_samples = [
    {"text": "阅读下面的文言文，完成后面的题目。子曰：学而不思则罔，思而不学则殆。", "label": "语文"},
    {"text": "请以'我的梦想'为题，写一篇不少于600字的记叙文。要求：立意明确，内容充实。", "label": "语文"},
    {"text": "赏析诗句'春风又绿江南岸，明月何时照我还'中'绿'字的妙处。", "label": "语文"},
    {"text": "下列词语中，加点字注音完全正确的一项是：A) 惬意(qiè) B) 踌躇(zhù)", "label": "语文"},
    {"text": "修改下面的病句：通过这次活动，使我明白了很多道理。", "label": "语文"},
    {"text": "默写古诗《静夜思》。床前明月光，疑是地上霜。举头望明月，低头思故乡。", "label": "语文"},
    {"text": "分析小说《红楼梦》中林黛玉的人物形象。林黛玉多愁善感、才华横溢。", "label": "语文"},
    {"text": "下列句子中，运用了比喻修辞手法的是：A) 他像一只猴子一样灵活。", "label": "语文"},
    {"text": "解释下列词语的意思：囫囵吞枣、掩耳盗铃、亡羊补牢。", "label": "语文"},
    {"text": "阅读现代文，回答问题：作者在文中表达了怎样的思想感情？", "label": "语文"},
    {"text": "请将下列句子排列成一段通顺的话：①春天来了 ②小草发芽了 ③花儿开了", "label": "语文"},
    {"text": "下列句子中，标点符号使用正确的一项是：A) 他说：'我很好。'", "label": "语文"},
    {"text": "根据上下文，填写合适的词语：他____地完成了任务。", "label": "语文"},
    {"text": "请写出下列成语的近义词：高兴——快乐、悲伤——难过。", "label": "语文"},
    {"text": "分析议论文的论证方法：举例论证、道理论证、对比论证。", "label": "语文"},
]

chemistry_samples = [
    {"text": "写出氯化钠的化学式：NaCl。氯化钠是由钠离子和氯离子构成的离子化合物。", "label": "化学"},
    {"text": "配平化学方程式：Fe + O₂ → Fe₂O₃。配平后为 4Fe + 3O₂ = 2Fe₂O₃。", "label": "化学"},
    {"text": "pH=3的溶液是酸性还是碱性？pH<7为酸性，所以是酸性溶液。", "label": "化学"},
    {"text": "电解水的化学方程式：2H₂O = 2H₂↑ + O₂↑。正极产生氧气，负极产生氢气。", "label": "化学"},
    {"text": "计算2mol H₂的质量。H₂的摩尔质量为2g/mol，质量 = 2×2 = 4g。", "label": "化学"},
    {"text": "下列物质中，属于有机物的是：A) 甲烷(CH₄) B) 氯化钠(NaCl)", "label": "化学"},
    {"text": "浓硫酸具有吸水性、脱水性和强氧化性。稀释浓硫酸时应将酸倒入水中。", "label": "化学"},
    {"text": "写出碳酸钠与盐酸反应的化学方程式：Na₂CO₃ + 2HCl = 2NaCl + H₂O + CO₂↑。", "label": "化学"},
    {"text": "元素周期表中，第一周期有哪些元素？H和He。", "label": "化学"},
    {"text": "下列反应属于氧化还原反应的是：A) Fe + CuSO₄ = FeSO₄ + Cu", "label": "化学"},
    {"text": "求0.1mol/L NaOH溶液的pH。pOH = 1，pH = 14 - 1 = 13。", "label": "化学"},
    {"text": "金属活动性顺序：K、Ca、Na、Mg、Al、Zn、Fe、Sn、Pb、(H)、Cu、Ag、Au。", "label": "化学"},
    {"text": "写出乙醇的分子式和结构简式。分子式C₂H₆O，结构简式CH₃CH₂OH。", "label": "化学"},
    {"text": "下列物质中，能使澄清石灰水变浑浊的是：A) CO₂ B) O₂", "label": "化学"},
    {"text": "化学平衡移动原理（勒沙特列原理）：如果改变影响平衡的一个条件，平衡将向减弱这种改变的方向移动。", "label": "化学"},
]

biology_samples = [
    {"text": "DNA的全称是什么？脱氧核糖核酸。DNA是主要的遗传物质。", "label": "生物"},
    {"text": "光合作用的场所是叶绿体。光合作用将光能转化为化学能。", "label": "生物"},
    {"text": "细胞分裂的方式有哪些？有丝分裂和减数分裂。", "label": "生物"},
    {"text": "人体最大的器官是什么？皮肤。皮肤具有保护、排泄等功能。", "label": "生物"},
    {"text": "基因的表达包括转录和翻译两个过程。转录在细胞核中进行，翻译在核糖体上进行。", "label": "生物"},
    {"text": "生态系统由哪些部分组成？生产者、消费者、分解者和非生物环境。", "label": "生物"},
    {"text": "ATP的全称是什么？三磷酸腺苷。ATP是细胞的能量货币。", "label": "生物"},
    {"text": "人体消化系统包括哪些器官？口腔、食道、胃、小肠、大肠等。", "label": "生物"},
    {"text": "达尔文的自然选择学说包括哪些内容？过度繁殖、生存斗争、遗传变异、适者生存。", "label": "生物"},
    {"text": "细胞膜的主要成分是什么？磷脂和蛋白质。细胞膜具有选择透过性。", "label": "生物"},
    {"text": "人体血液循环分为体循环和肺循环。体循环将氧气输送到全身。", "label": "生物"},
    {"text": "酶的特性有哪些？高效性、专一性、作用条件温和。", "label": "生物"},
    {"text": "减数分裂产生的生殖细胞中染色体数目是体细胞的一半。", "label": "生物"},
    {"text": "人体免疫系统包括哪些部分？免疫器官、免疫细胞、免疫活性物质。", "label": "生物"},
    {"text": "食物链的起点是什么？生产者。能量沿着食物链单向流动、逐级递减。", "label": "生物"},
]

history_samples = [
    {"text": "辛亥革命发生在哪一年？1911年。辛亥革命推翻了清王朝的统治。", "label": "历史"},
    {"text": "唐朝的开国皇帝是谁？李渊。唐朝是中国历史上最强盛的朝代之一。", "label": "历史"},
    {"text": "第一次世界大战爆发于哪一年？1914年。以萨拉热窝事件为导火索。", "label": "历史"},
    {"text": "中国共产党成立于哪一年？1921年。中共一大在上海召开。", "label": "历史"},
    {"text": "秦始皇统一六国是在哪一年？公元前221年。建立了中国历史上第一个统一的封建王朝。", "label": "历史"},
    {"text": "鸦片战争发生在哪一年？1840年。中国开始沦为半殖民地半封建社会。", "label": "历史"},
    {"text": "第二次世界大战的转折点是什么战役？斯大林格勒战役。", "label": "历史"},
    {"text": "明朝的开国皇帝是谁？朱元璋。明朝加强了中央集权。", "label": "历史"},
    {"text": "法国大革命发生在哪一年？1789年。攻占巴士底狱标志着革命开始。", "label": "历史"},
    {"text": "中国抗日战争胜利是在哪一年？1945年。日本宣布无条件投降。", "label": "历史"},
    {"text": "工业革命开始于哪个国家？英国。以珍妮纺纱机的发明为标志。", "label": "历史"},
    {"text": "汉武帝时期采取了哪些措施加强中央集权？推恩令、盐铁官营、罢黜百家独尊儒术。", "label": "历史"},
    {"text": "俄国十月革命发生在哪一年？1917年。建立了世界上第一个社会主义国家。", "label": "历史"},
    {"text": "宋朝分为北宋和南宋。北宋都城开封，南宋都城临安。", "label": "历史"},
    {"text": "郑和下西洋发生在哪个朝代？明朝。郑和七次下西洋，最远到达非洲东海岸。", "label": "历史"},
]

geography_samples = [
    {"text": "地球的赤道周长约为多少？约40000公里。赤道是最长的纬线。", "label": "地理"},
    {"text": "世界上最大的洋是什么？太平洋。太平洋面积约占地球表面积的三分之一。", "label": "地理"},
    {"text": "中国的首都是哪里？北京。北京是中国的政治、文化中心。", "label": "地理"},
    {"text": "世界上最长的河流是什么？尼罗河。尼罗河全长约6670公里。", "label": "地理"},
    {"text": "地球自转一周需要多长时间？24小时。自转产生昼夜交替。", "label": "地理"},
    {"text": "中国四大高原是哪些？青藏高原、内蒙古高原、黄土高原、云贵高原。", "label": "地理"},
    {"text": "世界上最大的沙漠是什么？撒哈拉沙漠。位于非洲北部。", "label": "地理"},
    {"text": "地球公转一周需要多长时间？一年。公转产生四季变化。", "label": "地理"},
    {"text": "中国最长的河流是什么？长江。长江全长约6300公里。", "label": "地理"},
    {"text": "世界上面积最大的国家是什么？俄罗斯。面积约1707万平方公里。", "label": "地理"},
    {"text": "中国的气候类型有哪些？热带季风气候、亚热带季风气候、温带季风气候等。", "label": "地理"},
    {"text": "板块构造学说认为地球岩石圈分为六大板块。板块交界处多火山地震。", "label": "地理"},
    {"text": "世界上人口最多的国家是什么？中国。人口约14亿。", "label": "地理"},
    {"text": "中国的海岸线长约多少？约18000公里。", "label": "地理"},
    {"text": "洋流分为暖流和寒流。暖流增温增湿，寒流降温减湿。", "label": "地理"},
]

politics_samples = [
    {"text": "我国的根本政治制度是什么？人民代表大会制度。", "label": "政治"},
    {"text": "社会主义核心价值观的基本内容是什么？富强、民主、文明、和谐，自由、平等、公正、法治，爱国、敬业、诚信、友善。", "label": "政治"},
    {"text": "我国的国家性质是什么？人民民主专政的社会主义国家。", "label": "政治"},
    {"text": "中国共产党的根本宗旨是什么？全心全意为人民服务。", "label": "政治"},
    {"text": "依法治国的基本要求是什么？有法可依、有法必依、执法必严、违法必究。", "label": "政治"},
    {"text": "我国的基本经济制度是什么？公有制为主体、多种所有制经济共同发展。", "label": "政治"},
    {"text": "公民的基本权利有哪些？选举权和被选举权、人身自由权、言论自由等。", "label": "政治"},
    {"text": "和平共处五项原则的内容是什么？互相尊重主权和领土完整、互不侵犯、互不干涉内政、平等互利、和平共处。", "label": "政治"},
    {"text": "我国的政党制度是什么？中国共产党领导的多党合作和政治协商制度。", "label": "政治"},
    {"text": "社会主义的本质是什么？解放生产力，发展生产力，消灭剥削，消除两极分化，最终达到共同富裕。", "label": "政治"},
    {"text": "我国的民族政策是什么？民族平等、民族团结、各民族共同繁荣。", "label": "政治"},
    {"text": "社会主义市场经济的基本特征是什么？坚持公有制的主体地位、以共同富裕为根本目标、能够实行科学的宏观调控。", "label": "政治"},
    {"text": "公民的基本义务有哪些？维护国家统一和民族团结、遵守宪法和法律、依法服兵役等。", "label": "政治"},
    {"text": "中国特色社会主义的本质特征是什么？中国共产党领导。", "label": "政治"},
    {"text": "我国的根本大法是什么？宪法。宪法具有最高的法律效力。", "label": "政治"},
]

professional_samples = [
    {"text": "编写一个Python程序，计算斐波那契数列的第n项。使用递归或迭代方法实现。", "label": "专业课"},
    {"text": "什么是面向对象编程？面向对象编程具有封装、继承、多态三大特性。", "label": "专业课"},
    {"text": "TCP/IP协议分为哪几层？应用层、传输层、网络层、数据链路层。", "label": "专业课"},
    {"text": "数据库中的事务具有哪些特性？ACID：原子性、一致性、隔离性、持久性。", "label": "专业课"},
    {"text": "什么是机器学习？机器学习是让计算机从数据中学习规律的方法。", "label": "专业课"},
    {"text": "HTTP和HTTPS的区别是什么？HTTPS使用SSL/TLS加密传输数据，更安全。", "label": "专业课"},
    {"text": "什么是数据结构？数据结构是组织和存储数据的方式，如数组、链表、树、图等。", "label": "专业课"},
    {"text": "什么是算法复杂度？算法复杂度包括时间复杂度和空间复杂度。", "label": "专业课"},
    {"text": "什么是云计算？云计算是通过网络提供计算资源的服务模式。", "label": "专业课"},
    {"text": "什么是区块链？区块链是一种去中心化的分布式账本技术。", "label": "专业课"},
    {"text": "什么是API？API是应用程序接口，用于不同软件之间的通信。", "label": "专业课"},
    {"text": "什么是Git？Git是一种分布式版本控制系统。", "label": "专业课"},
    {"text": "什么是Docker？Docker是一种容器化技术，用于部署和运行应用。", "label": "专业课"},
    {"text": "什么是RESTful API？RESTful API是基于REST架构风格的API设计。", "label": "专业课"},
    {"text": "什么是深度学习？深度学习是使用多层神经网络进行机器学习的方法。", "label": "专业课"},
]

other_samples = [
    {"text": "下列词语中，没有错别字的一项是：A) 按部就班 B) 安祥", "label": "其他"},
    {"text": "请列举三种常见的修辞手法：比喻、拟人、夸张。", "label": "其他"},
    {"text": "下列句子中，成语使用正确的是：A) 他的演讲引人入胜。", "label": "其他"},
    {"text": "请写出五个常见的成语：一心一意、二话不说、三心二意、四面八方、五颜六色。", "label": "其他"},
    {"text": "下列标点符号使用正确的一项是：A) 他说：'我来了。'", "label": "其他"},
]

train_data.extend(math_samples)
train_data.extend(english_samples)
train_data.extend(physics_samples)
train_data.extend(chinese_samples)
train_data.extend(chemistry_samples)
train_data.extend(biology_samples)
train_data.extend(history_samples)
train_data.extend(geography_samples)
train_data.extend(politics_samples)
train_data.extend(professional_samples)
train_data.extend(other_samples)

os.makedirs(os.path.dirname(__file__), exist_ok=True)
with open(os.path.join(os.path.dirname(__file__), 'train_data.json'), 'w', encoding='utf-8') as f:
    json.dump(train_data, f, ensure_ascii=False, indent=2)

print(f"训练数据已生成，共 {len(train_data)} 条样本")
print(f"各学科样本数：")
for subject in SUBJECTS:
    count = sum(1 for item in train_data if item['label'] == subject)
    print(f"  {subject}: {count} 条")