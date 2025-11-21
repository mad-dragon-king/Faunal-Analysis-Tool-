# Faunal-Analysis-Tool-

Perform basic cleaning and organization of animal bone data excavated from the site, and calculate NISP, MNI, and MNE.

1. 程序简介

Faunal Analysis Tool 是一个基于 Python 的考古动物骨骼数据分析程序，支持：

自动清洗骨骼数据表格

生成粗略的 NISP / MNI/MNE统计 ； 生成 NISP / MNI 环形饼图（支持中文标签）；检查不规范数据进行二次核查；

输出分析结果 Excel 文件

可直接运行，无需安装 Python（通过打包成 .exe）

2. 文件结构

faunal_analysis_package/

│

├─ faunal_analysis.exe      # 主程序，可直接双击运行

├─ data_test2.xlsx          # 示例数据文件（可替换为用户自己的数据）

└─  README.md                # 使用说明

3. 使用方法

3.1 运行程序

将 .exe 文件和 Excel 数据文件放在同一文件夹下。

双击运行 faunal_analysis.exe。

3.2 输入数据文件

程序启动时，会提示输入要处理的 Excel 文件路径：

请输入要处理的 Excel 文件路径（回车使用默认: data_test2.xlsx）：

***注意：文件路径不要包含引号！会导致路径错误！

回车：使用默认文件 data_test2.xlsx。

自定义路径：输入完整文件路径，例如：

D:/MyData/my_faunal_data.xlsx

***注意：文件路径不要包含引号！会导致路径错误！

⚠️ 注意：Windows 下可以使用 / 或 \\ 作为分隔符。

程序会检查文件是否存在，如果路径错误，会提示重新输入。

4. 数据要求

支持 Excel 文件（.xlsx 或 .xls）

必须包含程序要求的列名（务必一模一样，只能多不能少）：

骨骼编号	

探方	

单位	

层位	

分期	

动物种属	

左/右	

骨骼名称	

骨骼完整程度	

列名首尾不能有多余空格。程序会自动清洗部分数据，但缺少关键列会提示警告。请再次检查自己的数据，第一行是否是列名，不能是合并表格等其他格式

5. 输出结果
   
默认输出文件和图片会保存在 程序运行的当前文件夹：

环形饼图：nisp_mni_pies.png

清洗后的数据表将会有6个：

cleaning_trace.xlsx ：清洗阶段变动过的数据，例如含有“？”、“?”、“-”、“不明动物”、“待查动物”、“空格 ”将不会被列入计算

注意：

①本程序中对于骨骼部位含有问号的数据采取了宽松处理，既去掉问号后仍然参与计算，如果想要严格处理含有问号的骨骼部位，
请自行修改源码def clean_question_marks(text, keep_uncertain=True) 改为 keep_uncertain=False

②在“左/右”这一列中，请只使用“左”或“右”进行区分，其余均不进行处理

③在骨骼完整程度中，请只使用'>3/4', '>1/2', '<1/2'进行区分

result_nisp.xlsx：NISP的结果

result_excluded_nisp.xlsx：不被列入计算NISP的数据（便于核查，多半为数据不规范）

result_mni.xlsx：MNI的结果

result_excluded_mni.xlsx：不被列入计算MNI的数据（便于核查，多半为数据不规范）

result_mne.xlsx：MNE的结果

6. 注意事项

系统兼容性

Windows 系统可直接运行 .exe

暂不考虑LINUX和MAC系统

文件路径

Windows 下使用路径时可用 / 或 \\

**注意：不要有引号

不要在文件名或路径中使用中文特殊字符，以避免异常。

因为涉及到骨骼归类中文处理会比较麻烦，所以在处理骨骼部位这一列时会进行翻译，目前暂时有的对照表如下，如果需要改动请自行在config.py文件里进行删减

7. 联系方式

如在使用过程中遇到问题，请联系程序作者：

邮箱  1966995825@qq.com/ 小红书95224893272

BONE_NAME_MAP = {
    # 头部骨骼
    "头骨": "skull",
    "下颌骨": "mandible",
    "上颌骨": "maxilla",
    "额骨": "frontal bone",
    "颞骨": "temporal bone",
    "颧骨": "zygomatic",
    "顶骨": "parietal",
    "基枕骨": "basioccipital",
    "腭骨": "palatine",
    "齿骨": "dentary",
    "前颌骨": "premaxilla",
    "颌前骨": "premaxilla",
    "方骨": "quadrate",
    "舌骨": "hyoid",
    "额前骨": "frontoparietal bone",
    
    # 牙齿
    "臼齿": "molar",
    "切齿": "incisor",
    "犬齿": "canine",
    "齿": "tooth",
    "臼齿残块": "molar fragment",
    
    # 脊柱
    "脊椎": "vertebra",
    "颈椎": "cervical vertebra",
    "胸椎": "thoracic vertebra",
    "腰椎": "lumbar vertebra",
    "尾椎": "caudal vertebra",
    "荐骨": "sacrum",
    "寰椎": "atlas",
    "枢椎": "axis",
    "寰锥": "atlantoaxial complex",
    "第一腰椎": "first lumbar vertebra",
    "第二腰椎": "second lumbar vertebra",
    "第六腰椎": "sixth lumbar vertebra",
    "第六或第七腰椎": "lumbar vertebra VI or VII",
    "第三颈椎": "third cervical vertebra",
    "第四颈椎": "fourth cervical vertebra",
    "第七颈椎": "seventh cervical vertebra",
    "第6颈椎": "sixth cervical vertebra",
    
    # 上肢骨骼
    "肩胛骨": "scapula",
    "锁骨": "clavicle",
    "肱骨": "humerus",
    "尺骨": "ulna",
    "桡骨": "radius",
    "上腕骨": "upper arm bone",
    
    # 下肢骨骼
    "盆骨": "pelvis",
    "髋骨": "ilium",
    "股骨": "femur",
    "髌骨": "patella",
    "胫骨": "tibia",
    "腓骨": "fibula",
    "踝骨": "ankle bone",
    "楔骨": "cuneiform",
    
    # 手足骨骼
    "腕骨": "carpal",
    "掌骨": "metacarpal",
    "指/趾骨": "phalanx",
    "第一指/趾骨": "first phalanx",
    "第二指/趾骨": "second phalanx",
    "第三指/趾骨": "third phalanx",
    "跗骨": "tarsal",
    "跖骨": "metatarsal",
    "跟骨": "calcaneus",
    "距骨": "talus",
    "趾骨": "toe phalanx",
    "指骨": "phalange",
    "第一趾骨": "first toe phalanx",
    "第二趾骨": "second toe phalanx",
    "第二指骨": "second finger phalanx",
    
    # 腕部和跗部特定骨骼
    "桡腕": "radiocarpal",
    "尺腕": "ulnocarpal",
    "副腕": "accessory carpal",
    "副腕骨": "accessory carpal",
    "中间腕": "intermediate carpal",
    "第四腕": "carpal IV",
    "第四腕骨": "carpal IV",
    "第三跗骨": "tarsal III",
    "第四跗骨": "tarsal IV",
    "胫跗骨": "tibiotarsus",
    "腕掌骨": "carpometacarpus",
    "跗跖骨": "tarsometatarsus",
    
    # 籽骨和软骨
    "远籽骨": "distal sesamoid",
    "近籽骨": "proximal sesamoid",
    "肋软骨": "costal cartilage",
    
    # 特殊结构
    "肋骨": "rib",
    "角": "horn",
    "鹿角": "antler",
    "黄牛角": "cattle horn",
    "刺": "spine",
    "壳": "shell",
    "背甲": "carapace",
    "腹甲": "plastron",
    
    # 鱼类骨骼
    "鳃盖骨": "opercular bone",
    "前鳃盖骨": "preopercular",
    "咽骨": "pharyngeal bone",
    "鳍棘": "fin spine",
    "胸鳍棘": "pectoral spine",
    "背鳍棘": "dorsal fin spine",
    "主鳃盖骨": "opercular",
    "角舌骨": "ceratohyal",
    "舌颌骨": "ceratobranchial",
    "后匙骨": "epihyal",
    "上舌骨": "epibranchial",
    "鳃骨条骨": "branchiostegal ray",
    "前鳃骨骨": "branchiostegal bone",
    
    # 复合结构和部位
    "尺骨和桡骨": "ulna and radius",
    "胫骨和腓骨": "tibia and fibula",
    "上颌骨和颧骨": "maxilla and zygomatic",
    "额前骨和上颌骨": "frontoparietal + maxilla",
    "额前骨 上颌骨": "frontoparietal + maxilla",
    "掌跖骨": "metapodial",
    "第三/第四掌/跖骨": "metapodial III/IV",
    "3/4掌跖骨": "metapodial III/IV",
    "第二或第五掌跖骨": "metapodial II or V",
    "距骨和中央跗骨": "astragalus + central tarsal",
    "股骨或胫骨": "femur or tibia",
    
    # 具体命名骨骼
    "中央跗骨": "central tarsal",
    "中心跗骨": "central tarsal",
    "第2和第3腕骨": "carpals II and III",
    "第4腕骨": "carpal IV",
    "第2和第3跗骨": "tarsals II and III",
    "第二和第三跗骨": "tarsals II and III",
    
    # 解剖部位和特征
    "关节骨": "articular",
    "关节面": "articular surface",
    "与胸鳍相接部分": "pectoral articulation",
    "长骨骨干": "diaphysis",
    "近端": "proximal end",
    "外髁": "lateral condyle",
    "肋骨体中间段": "midshaft rib",
    "跗第一指/趾骨": "first tarsal phalanx",
    "大指近指节骨": "proximal phalanx (hallux)",
    "大指中指节骨": "middle phalanx (hallux)",
    
    # 特殊类型
    "假棘": "false spine",
    "棘刺": "spiny process",
    "胸鳍刺": "pectoral spine",
    
    # 一般分类
    "长骨": "long bone",
    "碎骨": "fragmented bone",
    "不明骨": "unidentified",
    "下颌骨残块": "mandible fragment",
    
    # 具体编号骨骼
    "第一掌骨": "first metacarpal",
    "第二掌骨": "second metacarpal",
    "第三掌骨": "third metacarpal",
    "第四掌骨": "fourth metacarpal",
    "第五掌骨": "fifth metacarpal",
    "第一跖骨": "first metatarsal", 
    "第二跖骨": "second metatarsal",
    "第三跖骨": "third metatarsal",
    "第四跖骨": "fourth metatarsal",
    "第五跖骨": "fifth metatarsal"
}

用途限定

本程序仅限 学术研究、教学和个人学习使用。

禁止用于商业盈利或销售行为。

数据与结果责任

程序仅为数据处理和统计工具，结果需结合专业判断解读。

作者对因程序使用导致的任何损失不承担责任。

法律声明
禁止未经授权的商业使用、剽窃或非法传播。

使用本程序即表示同意以上条款。

源码已上传至GITHUB
