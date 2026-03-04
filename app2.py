import streamlit as st
import json
import random
import time
import hashlib
from datetime import datetime
from typing import Dict, List
import plotly.graph_objects as go
import base64
import os

# ==================== 页面配置 ====================
st.set_page_config(
    page_title="天命兵器谱 · 江湖人请选择你的武器",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================== 简洁样式配置 ====================
def inject_custom_css():
    st.markdown("""
    <style>
    /* 主背景 - 简洁白底 */
    .main {
        background: #ffffff;
        color: #333333;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    
    /* 标题样式 */
    .title {
        font-family: 'Noto Serif SC', serif;
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        color: #222222;
        margin-bottom: 0.5rem;
        letter-spacing: 2px;
    }
    
    .subtitle {
        font-family: 'Noto Serif SC', serif;
        font-size: 1.2rem;
        text-align: center;
        color: #666666;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    
    /* 简洁分隔线 */
    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #999999, transparent);
        margin: 2rem 0;
        border: none;
    }
    
    /* 题目卡片 */
    .question-card {
        background: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 12px;
        padding: 2rem;
        margin: 1.5rem 0;
        transition: all 0.3s ease;
    }
    
    .question-card:hover {
        box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        transform: translateY(-2px);
        border-color: #6c757d;
    }
    
    /* 选项按钮 */
    .option-button {
        background: white;
        border: 2px solid #dee2e6;
        border-radius: 8px;
        padding: 1.2rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.2s ease;
        color: #495057;
        font-size: 1rem;
        width: 100%;
        text-align: left;
        font-family: inherit;
    }
    
    .option-button:hover {
        border-color: #6c757d;
        background-color: #f8f9fa;
    }
    
    .option-button.selected {
        border-color: #222222;
        background-color: #222222;
        color: white;
        font-weight: 500;
    }
    
    /* 进度条 */
    .progress-container {
        height: 6px;
        background: #e9ecef;
        border-radius: 3px;
        margin: 2rem 0;
        overflow: hidden;
    }
    
    .progress-bar {
        height: 100%;
        background: #222222;
        border-radius: 3px;
        transition: width 0.5s ease;
    }
    
    /* 结果卡片 */
    .result-card {
        background: white;
        border: 1px solid #e9ecef;
        border-radius: 16px;
        padding: 2rem;
        margin: 2rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.05);
    }
    
    /* 武器名称 - 雅称样式 */
    .weapon-name {
        font-family: 'Noto Serif SC', serif;
        font-size: 2.5rem;
        font-weight: 700;
        color: #8B4513;
        margin: 1rem 0;
        letter-spacing: 2px;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    /* 雅称解释 */
    .elegant-explanation {
        font-family: 'Noto Serif SC', serif;
        font-size: 0.95rem;
        color: #996633;
        text-align: center;
        font-style: italic;
        margin-bottom: 1rem;
        line-height: 1.4;
    }
    
    /* 称号样式 */
    .title-name {
        font-family: 'Noto Serif SC', serif;
        font-size: 1.4rem;
        color: #666666;
        margin: 0.5rem 0;
        font-weight: 400;
        font-style: italic;
        text-align: center;
    }
    
    /* 核心短语 */
    .core-phrase {
        font-size: 1.6rem;
        color: #222222;
        padding: 1rem;
        background: #f8f9fa;
        border-radius: 8px;
        margin: 1.5rem 0;
        border-left: 4px solid #222222;
        font-weight: 500;
        text-align: center;
    }
    
    /* 按钮样式 */
    .stButton > button {
        background: #222222;
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 8px;
        font-size: 1rem;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: #444444;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    /* 次要按钮 */
    .stButton > button[kind="secondary"] {
        background: white;
        color: #222222;
        border: 2px solid #dee2e6;
    }
    
    .stButton > button[kind="secondary"]:hover {
        border-color: #222222;
        background: #f8f9fa;
    }
    
    /* 标签样式 */
    .tag {
        display: inline-block;
        background: #f8f9fa;
        color: #666666;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.9rem;
        margin: 0.25rem;
        border: 1px solid #dee2e6;
    }
    
    /* 武器图片容器 */
    .weapon-image-container {
        text-align: center;
        margin: 2rem 0;
        padding: 2rem;
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 16px;
        border: 1px solid #dee2e6;
        position: relative;
        overflow: hidden;
    }
    
    .ink-mask {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><path d="M0,0 Q200,50 400,0 L400,300 Q200,250 0,300 Z" fill="rgba(0,0,0,0.02)"/></svg>');
        opacity: 0.3;
        pointer-events: none;
    }
    
    /* 揭示按钮 */
    .reveal-btn {
        background: linear-gradient(135deg, #222222 0%, #444444 100%);
        color: white;
        border: none;
        padding: 1rem 3rem;
        border-radius: 50px;
        font-size: 1.2rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .reveal-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
        background: linear-gradient(135deg, #444444 0%, #222222 100%);
    }
    
    /* 结果揭示容器 */
    .result-reveal {
        text-align: center;
        padding: 3rem 2rem;
        animation: fadeInUp 1s ease-out 0.5s both;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* 性别选择卡片 */
    .gender-card {
        padding: 2rem;
        border-radius: 12px;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .gender-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }
    
    /* 江湖名号输入 */
    .nickname-input {
        font-family: 'Noto Serif SC', serif;
        font-size: 1.2rem;
        padding: 1rem;
        border: 2px solid #dee2e6;
        border-radius: 8px;
        width: 100%;
        text-align: center;
    }
    
    .nickname-input:focus {
        border-color: #8B4513;
        outline: none;
    }
    
    /* 隐藏Streamlit默认元素 */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* 响应式调整 */
    @media (max-width: 600px) {
    /* 武器预览区域：强制每行2列 */
    .stHorizontalBlock {
        flex-wrap: wrap !important;
    }
    .stHorizontalBlock > div {
        flex: 0 0 50% !important;
        max-width: 50% !important;
        padding: 0.5rem !important;
    }
    
    /* 结果页图片容器：限制高度，避免图片太大 */
    .weapon-image-container img {
        max-height: 300px;
        width: auto;
        object-fit: contain;
    }
    
    /* 调整边距，让内容更紧凑 */
    .weapon-image-container {
        padding: 1rem;
        margin: 1rem 0;
    }
    
    /* 核心短语字体稍微缩小 */
    .core-phrase {
        font-size: 1.3rem;
    }
}
    
    <link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@300;400;500;700&display=swap" rel="stylesheet">
    """, unsafe_allow_html=True)

# ==================== 初始化Session State ====================
def init_session_state():
    """初始化会话状态"""
    # 用户信息
    if 'user_nickname' not in st.session_state:
        st.session_state.user_nickname = None
    
    if 'user_gender' not in st.session_state:
        st.session_state.user_gender = None
    
    # 测试状态
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    
    if 'answers' not in st.session_state:
        st.session_state.answers = {}
    
    if 'test_completed' not in st.session_state:
        st.session_state.test_completed = False
    
    if 'result_data' not in st.session_state:
        st.session_state.result_data = None
    
    if 'user_id' not in st.session_state:
        # 生成唯一用户ID
        st.session_state.user_id = hashlib.md5(
            str(datetime.now().timestamp()).encode() + 
            str(random.random()).encode()
        ).hexdigest()[:12]
    
    if 'start_time' not in st.session_state:
        st.session_state.start_time = datetime.now()
    
    if 'show_details' not in st.session_state:
        st.session_state.show_details = False
    
    if 'result_revealed' not in st.session_state:
        st.session_state.result_revealed = False
    
    if 'test_started' not in st.session_state:
        st.session_state.test_started = False

    # 【修复】初始化跳转对话框状态
    if 'show_jump_dialog' not in st.session_state:
        st.session_state.show_jump_dialog = False

# ==================== 武器类型定义（三字雅称） ====================
WEAPON_TYPES = {
    "血怒": {  # 内部标识不变，便于计分逻辑
        "title": "赤霄山·赤霄斩尊",
        "weapon": "赤霄斩",  # 显示给用户的三字雅称
        "elegant_explanation": "《楚辞》有云：'横飞阁兮赤霄'，赤霄为红霞漫天之天象，斩字显霸烈决绝",
        "core_phrase": "赤焰焚空，情义如山",
        "color": "#dc3545",
        "description": "霸烈如火，重情重义",
        "emoji": "⚔️",
        "poem_line": "赤刃出鞘焰焚空，情义双肩比山重。"
    },
    "青律": {
        "title": "琅琊阁·青锋令主",
        "weapon": "青锋令",
        "elegant_explanation": "青锋为剑之雅称，令者，律令也，寓君子心中圭臬",
        "core_phrase": "剑心通明，守序明德",
        "color": "#28a745",
        "description": "君子之风，仁者风范",
        "emoji": "🗡️",
        "poem_line": "身立琅琊沐清风，剑映日月守心灯。"
    },
    "镇岳": {
        "title": "玄武台·镇岳尊者",
        "weapon": "镇岳罡",
        "elegant_explanation": "罡者，天罡星也，取道家正气，镇守山岳，岿然不动",
        "core_phrase": "渊渟岳峙，大巧不工",
        "color": "#6c757d",
        "description": "沉稳厚重，坚如磐石",
        "emoji": "🛡️",
        "poem_line": "玄剑无华守天工，厚土载物不言功。"
    },
    "流云": {
        "title": "烟雨坪·流云仙客",
        "weapon": "流云袖",
        "elegant_explanation": "取自'水云身'之意境，行云流水，袖舞乾坤，逍遥无羁",
        "core_phrase": "自在逍遥，智慧超然",
        "color": "#17a2b8",
        "description": "洒脱不羁，逍遥天地",
        "emoji": "🎐",
        "poem_line": "一柄云扇摇清风，身似闲鹤游碧空。"
    },
    "诡谲": {
        "title": "无常道·千机使者",
        "weapon": "千机变",
        "elegant_explanation": "千般机巧，变化无穷，取自《易经》生生不息之变易",
        "core_phrase": "千机莫测，智谋深远",
        "color": "#6f42c1",
        "description": "奇诡多变，不循常规",
        "emoji": "🌀",
        "poem_line": "双钺分合诡道藏，正奇相生术无常。"
    },
    "洞幽": {
        "title": "天机阁·洞玄伞主",
        "weapon": "洞玄机",
        "elegant_explanation": "洞彻玄机，天罗密布，取《洞玄灵宝经》窥测天机之意",
        "core_phrase": "神机天算，洞察先机",
        "color": "#20c997",
        "description": "掌控全局，算无遗策",
        "emoji": "🌂",
        "poem_line": "伞开如幕罗星象，世间纷扰掌中观。"
    },
    "惊弦": {
        "title": "落日崖·惊弦箭神",
        "weapon": "惊弦魄",
        "elegant_explanation": "弦惊而魄动，一箭穿云，取自《列子》惊弓之鸟，慑人心魂",
        "core_phrase": "一击惊神，专注精准",
        "color": "#fd7e14",
        "description": "静如止水，动若雷霆",
        "emoji": "🏹",
        "poem_line": "弓如满月挂崖松，箭似流星破长空。"
    },
    "燎原": {
        "title": "凌云烽·燎原先锋",
        "weapon": "燎原势",
        "elegant_explanation": "星火燎原，借势而发，取《孙子兵法》'如转圆石于千仞之山者，势也'",
        "core_phrase": "锐不可当，开拓先锋",
        "color": "#e83e8c",
        "description": "锐意进取，势如破竹",
        "emoji": "🔥",
        "poem_line": "枪挑烈焰出云峰，一往无前势如虹。"
    }
}

# ==================== 武器图片路径获取函数 ====================
def get_weapon_image_path(weapon_key: str, gender: str = "男") -> str:
    """根据武器和性别获取图片路径"""
    weapon_display_name = WEAPON_TYPES[weapon_key]["weapon"]
    return f"images/{gender}_{weapon_display_name}.png"

# ==================== 完整50题题库 ====================
QUESTIONS = [
    # ========== 卷一 · 入江湖（第1-5题）==========
    {
        'id': 1,
        'text': '月夜独酌，凉风穿庭。你望着杯中倒影，心中那缕最滚烫的江湖滋味是？',
        'options': [
            {'text': '烈酒灼喉——与知己并肩，刀光剑影的快意恩仇。', 'points': {'血怒': 2}},
            {'text': '清茶回甘——守心中规矩，黑白分明的磊落担当。', 'points': {'燎原': 2}},  # 原青律改为燎原
            {'text': '鲜果沁甜——抛却烦忧，山水自在一身轻的逍遥。', 'points': {'惊弦': 2}},
            {'text': '寒泉醒神——算尽机关，千里之外定乾坤的冷冽。', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 2,
        'text': '你第一次踏入江湖，是在什么时辰？',
        'options': [
            {'text': '破晓时分，晨雾未散，露水打湿了鞋袜。', 'points': {'青律': 2}},
            {'text': '正午烈日，官道上尘土飞扬，远处有酒旗招展。', 'points': {'血怒': 2}},
            {'text': '黄昏日暮，残阳如血，乌鸦掠过枯藤老树。', 'points': {'洞幽': 2}},
            {'text': '子夜月明，竹林深处有笛声若隐若现。', 'points': {'燎原': 2}}  # 原诡谲改为燎原
        ]
    },
    {
        'id': 3,
        'text': '你在一家江湖客栈落脚，店小二上来问你：“客官打尖还是住店？”你第一反应是？',
        'options': [
            {'text': '先要一壶热茶，问问附近有什么奇闻异事。', 'points': {'镇岳': 2}},
            {'text': '直接扔一锭银子：“上好的客房，再来两斤熟牛肉。”', 'points': {'血怒': 2}},
            {'text': '警惕地扫视四周，手不自觉地按了按腰间。', 'points': {'洞幽': 2}},  # 原惊弦改为洞幽
            {'text': '微微一笑：“小二哥，你们这儿……可有后门？”', 'points': {'诡谲': 2}}
        ]
    },
    {
        'id': 4,
        'text': '走进客房，你发现上一任房客在墙上留了一行字，你觉得写的是？',
        'options': [
            {'text': '“十年磨一剑，霜刃未曾试。”', 'points': {'镇岳': 2}},
            {'text': '“此生只合江湖老，辜负知己又一年。”', 'points': {'青律': 2}},
            {'text': '“小心！这店里的人……都不是人。”', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '“床底有密道，莫问我是谁。”', 'points': {'诡谲': 2}}
        ]
    },
    {
        'id': 5,
        'text': '夜半，你被一阵打斗声惊醒，推开窗看到后院有两个黑影在交手，你会？',
        'options': [
            {'text': '关窗睡觉，江湖恩怨江湖了，与我有何相干。', 'points': {'镇岳': 2}},
            {'text': '躲在窗后偷看，记下两人的招式路数。', 'points': {'洞幽': 2}},  # 原惊弦改为洞幽
            {'text': '抓起武器下楼，路见不平一声吼。', 'points': {'血怒': 2}},
            {'text': '翻窗出去，摸到后院看看有没有便宜可捡。', 'points': {'诡谲': 2}}
        ]
    },
    # ========== 卷二 · 见人心（第6-15题）==========
    {
        'id': 6,
        'text': '第二天清晨，你在床头发现一封信，没有署名，只有一句话：“昨日之事，切勿外传，否则……”你觉得省略号后面应该是什么？',
        'options': [
            {'text': '“否则你会有大麻烦。”', 'points': {'惊弦': 2}},
            {'text': '“否则你会错过一场大机缘。”', 'points': {'青律': 2}},
            {'text': '“否则明日此时，便是你的忌日。”', 'points': {'血怒': 2}},
            {'text': '没有字，只有一朵干枯的红色小花。', 'points': {'洞幽': 2}}  # 原诡谲改为洞幽
        ]
    },
    {
        'id': 7,
        'text': '你在集市上遇到一个卖艺的老人，他耍了一套剑法，你觉得？',
        'options': [
            {'text': '破绽百出，一看就是花架子骗钱的。', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '看似杂乱，实则暗藏玄机，此人深藏不露。', 'points': {'洞幽': 2}},
            {'text': '怪可怜的，扔几个铜板过去。', 'points': {'青律': 2}},
            {'text': '围观就好，既不戳穿也不施舍。', 'points': {'诡谲': 2}}
        ]
    },
    {
        'id': 8,
        'text': '茶馆里，几位大侠为“江湖立足靠什么”争论不休。你最认同谁？',
        'options': [
            {'text': '黑衣刀客：“手中刀快，便是道理。”', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '白袍儒生：“无规矩不成方圆，师门清誉乃立身之本。”', 'points': {'青律': 2}},
            {'text': '红衣女侠：“若无过命之交，寸步难行。”', 'points': {'燎原': 2}},
            {'text': '灰衫老者：“江湖险恶，胜负不在刀锋，在人心机谋。”', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 9,
        'text': '你最瞧不起哪种江湖人？',
        'options': [
            {'text': '背信弃义之徒。', 'points': {'燎原': 2}},  # 原青律改为燎原
            {'text': '恃强凌弱之辈。', 'points': {'血怒': 2}},
            {'text': '虚情假意之人。', 'points': {'惊弦': 2}},
            {'text': '装神弄鬼之流。', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 10,
        'text': '你最欣赏哪种江湖人？',
        'options': [
            {'text': '快意恩仇，刀下从不留无名之辈。', 'points': {'血怒': 2}},
            {'text': '隐于市井，大隐隐于朝。', 'points': {'洞幽': 2}},  # 原诡谲改为洞幽
            {'text': '重情重义，可以为朋友两肋插刀。', 'points': {'燎原': 2}},
            {'text': '逍遥自在，万事不挂心头。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 11,
        'text': '华山之巅，你已成当世第一。山下万人欢呼，你却感到一阵疲惫。此刻你最想：',
        'options': [
            {'text': '转身下山——此身已立绝顶，余途只与山风共寂寥。', 'points': {'镇岳': 2}},
            {'text': '眺望云外——此山既登，下一峰又在何处待我？', 'points': {'燎原': 2}},
            {'text': '仰天长笑——从今而后，天地是我，我是天地。', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '垂目静思——这名头，该落成怎样的棋局？', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 12,
        'text': '你在一个江湖集会上，偶然听到一群人在议论你，说你是“靠关系上位”、“武功都是别人教的”，你会？',
        'options': [
            {'text': '直接走过去，笑着问：“哪位想亲自领教一下？我保证只打脸。”', 'points': {'血怒': 2}},
            {'text': '默默记下这几张脸，以后有他们好看。', 'points': {'洞幽': 2}},
            {'text': '假装没听见，但一整晚心情都很差。', 'points': {'惊弦': 2}},
            {'text': '走到说话者面前，认真问：“你愿意教我吗？”——以退为进。', 'points': {'燎原': 2}}  # 原诡谲改为燎原
        ]
    },
    {
        'id': 13,
        'text': '你与一位素不相识的人被困绝境，两人只能活一个。对方突然跪地求饶，说他家中尚有老母幼子。你会？',
        'options': [
            {'text': '杀了他——我活，才有机会替他照顾家人。', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '让他活——我死，但求他记住这份恩情。', 'points': {'燎原': 2}},
            {'text': '和他谈条件——谁能活着出去，谁就去照顾对方的家人。', 'points': {'青律': 2}},
            {'text': '拖延时间——或许有转机，不急于这一刻。', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 14,
        'text': '你师父临终前交给你一个锦囊，说危急时刻才能打开，你会？',
        'options': [
            {'text': '当场打开，万一师父说的“危急”就是现在呢。', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '贴身收好，死到临头再看。', 'points': {'镇岳': 2}},
            {'text': '打开看过之后再缝上，神不知鬼不觉。', 'points': {'诡谲': 2}},
            {'text': '根本不信，说不定师父是在考验我。', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 15,
        'text': '你最怕失去的是？',
        'options': [
            {'text': '一身武功。', 'points': {'镇岳': 2}},
            {'text': '心中所爱。', 'points': {'燎原': 2}},
            {'text': '江湖名声。', 'points': {'青律': 2}},
            {'text': '自由自在。', 'points': {'血怒': 2}}  # 原惊弦改为血怒
        ]
    },
    # ========== 卷三 · 闻世事（第16-25题）==========
    {
        'id': 16,
        'text': '江湖传闻，东海之外有座仙岛，岛上有一株吃了可以增寿一甲子的灵芝，你会？',
        'options': [
            {'text': '立刻造船出海，这等机缘岂能错过。', 'points': {'血怒': 2}},
            {'text': '半信半疑，先打听清楚再行动。', 'points': {'洞幽': 2}},
            {'text': '嗤之以鼻，真有这等神物早被摘光了。', 'points': {'惊弦': 2}},
            {'text': '画下海图，高价卖给想去的人。', 'points': {'燎原': 2}}  # 原诡谲改为燎原
        ]
    },
    {
        'id': 17,
        'text': '武林盟主举办一场盛会，胜出者可以进入藏经阁选一本绝世秘籍，你？',
        'options': [
            {'text': '报名参加，这等机缘岂能错过。', 'points': {'燎原': 2}},
            {'text': '在台下看热闹，顺便押注谁赢。', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '乔装打扮混进去，看看有没有别的便宜可捡。', 'points': {'诡谲': 2}},
            {'text': '不屑一顾，秘籍算什么，我自有我的路。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 18,
        'text': '你在一处古战场遗迹中，发现一柄插在巨石上的残剑，剑身上隐隐有字。你认为那字写的是？',
        'options': [
            {'text': '“天下无双”——追求极致的力量。', 'points': {'血怒': 2}},
            {'text': '“护佑苍生”——守护的执念。', 'points': {'青律': 2}},
            {'text': '“随缘而往”——不执著于外物。', 'points': {'惊弦': 2}},
            {'text': '“破而后立”——毁灭中重生。', 'points': {'洞幽': 2}}  # 原诡谲改为洞幽
        ]
    },
    {
        'id': 19,
        'text': '翻开秘籍，第一页写着“练成此功者，可获得天下第一的美名，但会失去最重要的记忆”，你？',
        'options': [
            {'text': '合上书，不练了，记忆比虚名重要。', 'points': {'惊弦': 2}},
            {'text': '犹豫片刻，还是决定练。', 'points': {'燎原': 2}},
            {'text': '先记下内容，再考虑练不练。', 'points': {'洞幽': 2}},
            {'text': '大笑三声：“天下第一，要记忆何用！”', 'points': {'血怒': 2}}
        ]
    },
    {
        'id': 20,
        'text': '你在山中迷路，遇到一个白胡子老者，他问你：“年轻人，你可知此山叫什么名字？”你？',
        'options': [
            {'text': '恭敬行礼：“晚辈不知，请前辈指教。”', 'points': {'青律': 2}},
            {'text': '反问：“老丈您可知？”', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '随口胡诌：“此山叫……迷魂岭？”', 'points': {'诡谲': 2}},
            {'text': '懒得理他，继续找路。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 21,
        'text': '老者突然化作一阵青烟消失，地上留下一枚玉佩，你？',
        'options': [
            {'text': '捡起来，这肯定是仙缘。', 'points': {'燎原': 2}},  # 原诡谲改为燎原
            {'text': '不敢捡，怕是陷阱。', 'points': {'惊弦': 2}},
            {'text': '用树枝拨弄一下，看看有没有机关。', 'points': {'洞幽': 2}},
            {'text': '跪下磕头：“仙人收我为徒吧！”', 'points': {'血怒': 2}}
        ]
    },
    {
        'id': 22,
        'text': '深夜赶路，听到路边乱葬岗传来哭声，你？',
        'options': [
            {'text': '绕道走，晦气。', 'points': {'流云': 2}},
            {'text': '循声去看看，说不定有人需要帮助。', 'points': {'青律': 2}},
            {'text': '大声呵斥：“何方妖孽！”', 'points': {'诡谲': 2}},
            {'text': '找个地方躲起来观察。', 'points': {'血怒': 2}}  # 原惊弦改为血怒
        ]
    },
    {
        'id': 23,
        'text': '你在一座破庙中避雨，发现角落里蜷着一个浑身发抖的孩子。他抬头看你，眼神像一只受伤的幼兽。你会？',
        'options': [
            {'text': '脱下外衣披在他身上，问他家人何在。', 'points': {'燎原': 2}},
            {'text': '给他干粮，然后继续打坐，互不相扰。', 'points': {'流云': 2}},
            {'text': '警惕地观察他——这荒郊野岭，孩子从何而来？', 'points': {'洞幽': 2}},
            {'text': '蹲下身，笑着问：“要不要跟我走？”', 'points': {'血怒': 2}}  # 原惊弦改为血怒
        ]
    },
    {
        'id': 24,
        'text': '孩子说他是被拐卖的，逃出来已经三天没吃东西。你决定带他下山，但他说山下就有拐子的眼线。你会？',
        'options': [
            {'text': '让他换上你的衣服，护他下山。', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '先下山探路，确认安全再来接他。', 'points': {'洞幽': 2}},
            {'text': '教他几招防身术，让他自己走。', 'points': {'流云': 2}},
            {'text': '带他去报官，顺便领赏银。', 'points': {'诡谲': 2}}
        ]
    },
    {
        'id': 25,
        'text': '送走孩子后，你发现他偷偷在你包袱里塞了一块石头，石头上歪歪扭扭刻着“恩人”二字。你？',
        'options': [
            {'text': '心头一暖，将石头收进贴身行囊。', 'points': {'诡谲': 2}},
            {'text': '随手扔掉，江湖相逢，不必挂怀。', 'points': {'流云': 2}},
            {'text': '端详许久，想着若有缘再见，定要问他名字。', 'points': {'青律': 2}},
            {'text': '怀疑这石头另有玄机，仔细研究。', 'points': {'洞幽': 2}}
        ]
    },
    # ========== 卷四 · 定本心（第26-35题）==========
    {
        'id': 26,
        'text': '你在一场恶战中受了重伤，昏迷前你最后想到的是？',
        'options': [
            {'text': '我的仇还没报，不能死。', 'points': {'血怒': 2}},  # 原惊弦改为血怒
            {'text': '那个人……还会记得我吗？', 'points': {'燎原': 2}},
            {'text': '我藏的银子还没花完呢。', 'points': {'流云': 2}},
            {'text': '这辈子值了。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 27,
        'text': '醒来后发现救你的是一个面容丑陋的哑巴，你？',
        'options': [
            {'text': '感激涕零，救命之恩当涌泉相报。', 'points': {'青律': 2}},
            {'text': '有些嫌弃，但嘴上还是道谢。', 'points': {'流云': 2}},
            {'text': '怀疑他的动机，正常人谁会救陌生人。', 'points': {'惊弦': 2}},
            {'text': '问他想要什么报酬。', 'points': {'诡谲': 2}}
        ]
    },
    {
        'id': 28,
        'text': '伤愈后，哑巴递给你一张字条：“你该走了”，你？',
        'options': [
            {'text': '深深作揖，转身离去。', 'points': {'青律': 2}},
            {'text': '问他名字，日后好报答。', 'points': {'燎原': 2}},
            {'text': '不走，问他愿不愿意跟我一起闯荡江湖。', 'points': {'诡谲': 2}},
            {'text': '觉得他在赶人，心里不舒服。', 'points': {'流云': 2}}
        ]
    },
    {
        'id': 29,
        'text': '荒村夜宿，月光下有影闪过。你追至祠堂，案上供着四件旧物。你凝视其中一件——',
        'options': [
            {'text': '一方残砚，墨迹已干。', 'points': {'镇岳': 2}},
            {'text': '一根断弦，犹绷紧意。', 'points': {'惊弦': 2}},
            {'text': '半截火折，硝味未尽。', 'points': {'燎原': 2}},
            {'text': '一枚空匣，暗格微启。', 'points': {'诡谲': 2}}
        ]
    },
    {
        'id': 30,
        'text': '你遇到过最温暖的事是？',
        'options': [
            {'text': '陌生人递来的一碗热汤。', 'points': {'流云': 2}},
            {'text': '仇人手下留情放你一马。', 'points': {'惊弦': 2}},
            {'text': '有人替你挡了一刀。', 'points': {'燎原': 2}},
            {'text': '深夜有人给你盖被子。', 'points': {'青律': 2}}
        ]
    },
    {
        'id': 31,
        'text': '你遇到过最寒心的事是？',
        'options': [
            {'text': '被信任的人出卖。', 'points': {'诡谲': 2}},
            {'text': '看到无辜者被杀却无能为力。', 'points': {'青律': 2}},
            {'text': '发现师父教你的武功是假的。', 'points': {'洞幽': 2}},
            {'text': '被整个江湖误解。', 'points': {'流云': 2}}
        ]
    },
    {
        'id': 32,
        'text': '如果有一天你必须退出江湖，你会选择去哪里？',
        'options': [
            {'text': '江南水乡，开一间小酒馆。', 'points': {'流云': 2}},
            {'text': '塞外草原，牧马放羊。', 'points': {'惊弦': 2}},
            {'text': '深山洞府，闭关修炼。', 'points': {'镇岳': 2}},
            {'text': '哪也不去，江湖人死江湖路。', 'points': {'燎原': 2}}
        ]
    },
    {
        'id': 33,
        'text': '你觉得“侠”字最重要的是？',
        'options': [
            {'text': '武艺高强。', 'points': {'镇岳': 2}},
            {'text': '侠肝义胆。', 'points': {'诡谲': 2}},
            {'text': '济弱扶倾。', 'points': {'青律': 2}},
            {'text': '逍遥自在。', 'points': {'流云': 2}}
        ]
    },
    {
        'id': 34,
        'text': '多年后，你在一座小镇上再次闻到当年那股若有若无的香味。循香而去，是一家卖香囊的老铺。你？',
        'options': [
            {'text': '进店买一个，当作念想。', 'points': {'流云': 2}},
            {'text': '问掌柜这香味的来历，或许能解开当年之谜。', 'points': {'惊弦': 2}},
            {'text': '转身离开，有些事不必追根究底。', 'points': {'镇岳': 2}},
            {'text': '买下所有同款香囊，四处打听当年那人。', 'points': {'燎原': 2}}
        ]
    },
    {
        'id': 35,
        'text': '你受人之托护送一件宝物，途中遇到一个濒死的路人，他说只要给他喝一口你的水，就告诉你一个惊天秘密。你？',
        'options': [
            {'text': '给他水，秘密不重要，救人要紧。', 'points': {'燎原': 2}},
            {'text': '先听秘密，再决定给不给水。', 'points': {'诡谲': 2}},
            {'text': '不理会，任务为重。', 'points': {'镇岳': 2}},
            {'text': '给他水，但暗中观察他是否说谎。', 'points': {'惊弦': 2}}
        ]
    },
    # ========== 卷五 · 赴前缘（第36-45题）==========
    {
        'id': 36,
        'text': '你的师门遭逢大难，你带着小师妹逃亡。小师妹哭着问你：“我们还能回去吗？”你会？',
        'options': [
            {'text': '“一定能，我发誓重建师门。”', 'points': {'惊弦': 2}},
            {'text': '“先活下去，再说其他。”', 'points': {'镇岳': 2}},
            {'text': '“江湖之大，何处不可为家？”', 'points': {'流云': 2}},
            {'text': '“跟着我，我会保护你。”', 'points': {'青律': 2}}
        ]
    },
    {
        'id': 37,
        'text': '你在客栈听到隔壁有人密谋对付你的好友。他们计划下毒，你手上有解药，但一旦揭发，你潜伏的身份就会暴露。你会？',
        'options': [
            {'text': '立刻示警，好友性命要紧。', 'points': {'燎原': 2}},
            {'text': '暗中换掉毒药，再作打算。', 'points': {'惊弦': 2}},
            {'text': '将计就计，借机除掉对手。', 'points': {'诡谲': 2}},
            {'text': '静观其变，相信好友能应付。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 38,
        'text': '你获得一本失传已久的剑谱，但扉页上写着“此剑法出必见血，慎之”。你会？',
        'options': [
            {'text': '修习，但立誓只用于惩奸除恶。', 'points': {'青律': 2}},
            {'text': '毫不犹豫练成，强者为尊。', 'points': {'诡谲': 2}},
            {'text': '先搁置，等心境成熟再说。', 'points': {'流云': 2}},
            {'text': '研究其中奥秘，或许能改良。', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 39,
        'text': '如果让你选择，你希望你的兵器是？',
        'options': [
            {'text': '光明正大，堂堂正正。', 'points': {'青律': 2}},
            {'text': '出其不意，攻其不备。', 'points': {'惊弦': 2}},
            {'text': '轻盈灵巧，来去如风。', 'points': {'流云': 2}},
            {'text': '沉重如山，一力降十会。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 40,
        'text': '你更擅长？',
        'options': [
            {'text': '正面硬刚。', 'points': {'惊弦': 2}},
            {'text': '背后算计。', 'points': {'诡谲': 2}},
            {'text': '随机应变。', 'points': {'流云': 2}},
            {'text': '以静制动。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 41,
        'text': '你觉得自己的性格更像？',
        'options': [
            {'text': '火，热烈张扬。', 'points': {'诡谲': 2}},
            {'text': '水，温柔包容。', 'points': {'青律': 2}},
            {'text': '风，自由不羁。', 'points': {'流云': 2}},
            {'text': '山，沉稳内敛。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 42,
        'text': '如果非要用一种颜色形容你现在的状态，你觉得是？',
        'options': [
            {'text': '红——在燃烧，在热烈地活着。', 'points': {'惊弦': 2}},
            {'text': '青——还在生长，还没熟透。', 'points': {'流云': 2}},
            {'text': '白——空白，等待被书写。', 'points': {'青律': 2}},
            {'text': '黑——看不透，也不想被人看透。', 'points': {'洞幽': 2}}
        ]
    },
    {
        'id': 43,
        'text': '你得一盏“溯时灯”，可燃一刻，见已逝之人。灯芯将尽，你映出的面容是——',
        'options': [
            {'text': '引你入师门的老掌门。', 'points': {'青律': 2}},
            {'text': '替你挡刀而殁的结义者。', 'points': {'诡谲': 2}},
            {'text': '少年时放你远游的母亲。', 'points': {'流云': 2}},
            {'text': '你自己——十年前的你。', 'points': {'镇岳': 2}}
        ]
    },
    {
        'id': 44,
        'text': '旅途遇一独行客，邀你共饮。你会？',
        'options': [
            {'text': '问他去向。', 'points': {'青律': 2}},
            {'text': '观他手茧。', 'points': {'洞幽': 2}},
            {'text': '拍肩共饮。', 'points': {'惊弦': 2}},
            {'text': '让出干粮。', 'points': {'燎原': 2}}
        ]
    },
    {
        'id': 45,
        'text': '你耗尽三十年著成《破妄心经》，提笔拟扉页之语。墨落——',
        'options': [
            {'text': '“心正方能破妄。”', 'points': {'青律': 2}},
            {'text': '“情义即是我刃。”', 'points': {'惊弦': 2}},
            {'text': '“法无定法，然后知法。”', 'points': {'流云': 2}},  # 原诡谲改为流云
            {'text': '“见自己，见天地，见众生。”', 'points': {'镇岳': 2}}
        ]
    },
    # ========== 卷六 · 见真我（第46-50题）==========
    {
        'id': 46,
        'text': '你反复做同一个梦：你站在悬崖边，对面有一个人，但怎么也看不清脸，你觉得那个人？',
        'options': [
            {'text': '是曾被你辜负的人。', 'points': {'惊弦': 2}},
            {'text': '是你辜负了的人。', 'points': {'燎原': 2}},
            {'text': '是你自己。', 'points': {'镇岳': 2}},
            {'text': '是你一直在等的人。', 'points': {'流云': 2}}
        ]
    },
    {
        'id': 47,
        'text': '梦里的你在做一个决定，要么跳下去，要么转身离开，你在犹豫什么？',
        'options': [
            {'text': '跳下去可能会死，但也许会得到什么。', 'points': {'诡谲': 2}},
            {'text': '转身离开就永远错过了真相。', 'points': {'洞幽': 2}},
            {'text': '不知道对面是谁，不敢跳也不敢走。', 'points': {'流云': 2}},
            {'text': '其实已经决定了，只是在等一个理由。', 'points': {'燎原': 2}}
        ]
    },
    {
        'id': 48,
        'text': '醒来后，你发现枕边多了一样东西，你觉得是？',
        'options': [
            {'text': '一片羽毛。', 'points': {'流云': 2}},
            {'text': '一枚铜钱。', 'points': {'诡谲': 2}},
            {'text': '一片枯叶。', 'points': {'镇岳': 2}},
            {'text': '一滴泪痕。', 'points': {'惊弦': 2}}
        ]
    },
    {
        'id': 49,
        'text': '你突然想起，很多年前有一个算命先生对你说过一句话，你当时没在意，现在想起来，他说的是？',
        'options': [
            {'text': '“你这一生，注定孤独终老。”', 'points': {'镇岳': 2}},
            {'text': '“你的命，在你自己手里。”', 'points': {'惊弦': 2}},
            {'text': '“当月亮变成红色的时候，你会遇到那个人。”', 'points': {'诡谲': 2}},
            {'text': '“小心使剑的人。”', 'points': {'流云': 2}}
        ]
    },
    {
        'id': 50,
        'text': '此时此刻，你觉得自己最想要的是什么？',
        'options': [
            {'text': '一个答案。', 'points': {'洞幽': 1, '镇岳': 1}},
            {'text': '一个拥抱。', 'points': {'燎原': 1, '青律': 1}},  # 原流云改为青律
            {'text': '一场酣畅淋漓的战斗。', 'points': {'血怒': 1, '惊弦': 1}},
            {'text': '一壶酒，一个人，一整个江湖。', 'points': {'流云': 1, '诡谲': 1}}
        ]
    }
]

# ==================== 武器详细档案 ====================
WEAPON_DETAILS = {
    "血怒": {
        "poem": "赤刃出鞘焰焚空，情义双肩比山重。\n笑骂由心轻礼法，快意恩仇自英雄。\n刚极易折是真劫，柔情深藏方为宗。\n江湖路远须谨记：霸烈之下，守护为锋。",
        "personality": {
            "core": ["你灵魂如炽热熔岩，重情重义", "守护是你最深的本能，厌恶一切虚伪与算计", "信奉'恩必偿，仇必报'，行事但求痛快淋漓"],
            "behavior": ["似燎原之火，善以绝对的力量破开迷局", "常为先锋，气势夺人，能凝聚人心", "但也易成为众矢之的"],
            "warning": ["刚直易折，怒焰焚心", "需防小人激将，亦需学会'藏锋'", "莫让守护之心，反成伤人伤己的利刃"]
        },
        "martial_art": {
            "name": "燎原心诀",
            "essence": "聚势如星火，出击若燎原。不重繁复招式，唯信一刀中的。世间万难，皆可视为需劈开的顽石。",
            "modern_reflection": "在职场与生活中，你拥有强大的破局力和担当。适合攻坚、开拓，在关键时刻挺身而出。记住，真正的强大，是控制怒火，将力量用在最值得的方向。"
        },
        "destiny": {
            "partner": {"title": "流云扇主", "description": "TA的洒脱与智慧，如清风流水，能化你之刚猛为绕指柔，为你洞察机先，让你在冲锋时不至迷失。"},
            "rival": {"title": "诡谲钺使", "description": "你厌其诡诈阴柔，TA惧你直威刚猛。交锋时，切莫被其带入复杂算计的节奏，坚守你'一力降十会'的本心。"}
        },
        "representatives": ["萧峰（豪情盖世）", "项羽（霸烈无双）", "张飞（勇猛直率）"],
        "message": "赤霄斩非狂斩，是心头滚烫的热血。愿你这把刀，斩向的是世间不公，守护的是身后温情。你的江湖，当如烈酒，酣畅淋漓。"
    },
    "青律": {
        "poem": "身立琅琊沐清风，剑映日月守心灯。\n规矩方圆手中刻，仁德侠义肩上承。\n可叹人间多混沌，长愿浊世存清明。\n此身合是君子骨，一片冰心在玉壶。",
        "personality": {
            "core": ["你心有圭臬，行有准绳", "崇尚秩序与美德，将'有所为，有所不为'刻入灵魂", "是规则的守护者，亦是理想的践行者"],
            "behavior": ["如静水深流，行动前必三思，力求周全", "可靠，重诺，是他人眼中值得信赖的标杆", "但有时会因追求完美而显拘谨"],
            "warning": ["黑白太过分明，恐难容世间灰度", "需防道德洁癖，让原则成为冰冷的枷锁", "真正的'仁'，有时也需要懂得变通的智慧"]
        },
        "martial_art": {
            "name": "中正剑心",
            "essence": "不偏不倚，无过无不及。剑锋所指，即是道理所在。修心即是修剑，心正则剑直。",
            "modern_reflection": "你是团队中的稳定器与道德基石，擅长构建规则、维护公平。在需要公信力与长期建设的领域，你能大放异彩。记住，规则是为人服务的，有时需怀柔。"
        },
        "destiny": {
            "partner": {"title": "镇岳尊者", "description": "TA的沉稳厚重，是你理想最坚实的基石。你制定蓝图，TA负责落实，是侠之大者的最佳组合。"},
            "rival": {"title": "诡谲钺使", "description": "你恪守光明，TA游走阴影。你们代表了秩序与混沌的两极，冲突源于根本之道不同。"}
        },
        "representatives": ["郭靖（为国为民）", "包拯（铁面无私）", "诸葛亮（鞠躬尽瘁）"],
        "message": "持青锋令非为束人，是为律己，亦是护道。愿你这把剑，荡涤的是奸邪，捍卫的是人心中的良善与秩序。你的江湖，当如皓月，朗照乾坤。"
    },
    "镇岳": {
        "poem": "玄剑无华守天工，厚土载物不言功。\n大巧藏拙真境界，重锋无锐亦从容。\n危时方显擎天力，静处堪为万载松。\n江湖多少风波恶，一柱镇在浪潮中。",
        "personality": {
            "core": ["你沉稳如巍峨山岳，内核坚定，不慕浮华", "信奉'重剑无锋，大巧不工'", "追求的是最本质、最深厚的力量与智慧"],
            "behavior": ["行动迟缓却步步为营，谋定而后动", "是危难时最可靠的屏障，善于以绝对的实力和耐心化解危机", "不喜争斗，但无可撼动"],
            "warning": ["过度的沉稳可能显得保守、被动，错失良机", "需防因过于依赖'内力'而忽视了'招式'的灵动与变通", "有时也需要抬头看路"]
        },
        "martial_art": {
            "name": "坤元诀",
            "essence": "根基为要，厚积薄发。如大地承载万物，不动如山，动则地裂天崩。真正的力量源于日复一日的积累与沉淀。",
            "modern_reflection": "你是长期主义者，擅长需要深厚积累的领域（技术、学术、管理）。在浮躁的环境中，你的定力是稀缺财富。记住，有时需要为深厚的内力找到更巧妙的发力点。"
        },
        "destiny": {
            "partner": {"title": "青律剑君", "description": "TA的理想与规划，需要你的沉稳与实力来奠基。你是让蓝图变为现实的终极保障。"},
            "rival": {"title": "流云仙客", "description": "你重如泰山，TA轻若流云。TA的随性多变可能让你感到无从着力，你的沉重稳定也可能让TA觉得束缚。"}
        },
        "representatives": ["张三丰（道法自然）", "狄仁杰（老成谋国）", "司马懿（隐忍坚韧）"],
        "message": "山不言高，自极天。真正的强大无需喧哗。愿你这镇岳罡，守护的是岁月静好，沉淀的是无尽智慧。你的江湖，当如大地，默然承载一切。"
    },
    "流云": {
        "poem": "一柄云扇摇清风，身似闲鹤游碧空。\n名利何曾拘我性，山水自可入诗中。\n洞明世事皆笑谈，玲珑心窍解迷蒙。\n人间若缚逍遥客，便化青烟上九重。",
        "personality": {
            "core": ["你灵魂向往绝对的自由与美，厌恶一切僵化的束缚", "人生如戏，你既是观众，也是那个最有趣的玩家", "追求的是精神的超脱与体验的丰盈"],
            "behavior": ["如行云流水，无固定形迹", "凭借高超的智慧与情商，总能于复杂关系中游刃有余", "是出色的沟通者、创意者，但未必是规则的遵守者"],
            "warning": ["过度的逍遥可能显得缺乏责任感与深度", "需防聪明反被聪明误", "或因追求趣味而忽略了承诺与根基"]
        },
        "martial_art": {
            "name": "逍遥游",
            "essence": "乘天地之正，御六气之辩，以游无穷。心无挂碍，则身法自通。最大的束缚是心，最大的自由也是心。",
            "modern_reflection": "你在创意、艺术、外交、自由职业等领域天赋异禀。善于化解僵局，带来新视角。记住，真正的逍遥，是心有所寄（热爱）而不为物役，而非单纯的逃避。"
        },
        "destiny": {
            "partner": {"title": "血怒尊主", "description": "TA的热血与担当，需要你的智慧来引导方向。你能为TA的烈火注入灵动的风，让燃烧更有价值。"},
            "rival": {"title": "镇岳尊者", "description": "你重如泰山，TA轻若流云。TA的随性在你看来或是沉闷，你的跳脱在TA眼中或为轻浮。彼此难以理解对方的生命节奏。"}
        },
        "representatives": ["令狐冲（笑傲江湖）", "庄子（逍遥物外）", "唐伯虎（风流才子）"],
        "message": "流云袖底清风，吹散的是愁绪，带来的是心境。愿你这流云袖，不为取悦他人，只为舒展自我。你的江湖，当如一首即兴的诗，处处是风景。"
    },
    "诡谲": {
        "poem": "双钺分合诡道藏，正奇相生术无常。\n世人皆迷局中雾，我自笑看棋外光。\n破旧立新本我性，借力打力是寻常。\n莫道此途尽险恶，慧眼能辨忠与奸。",
        "personality": {
            "core": ["你天生视角独特，视规则为可破解的谜题", "崇尚智慧与效率，相信'法无禁止即可为'，甚至'法有禁止亦可绕'", "是规则的解构者与重构者"],
            "behavior": ["剑走偏锋，善用奇招", "乐于制定复杂计划，享受智力碾压的快感", "在混乱与变革中往往能抓住最大机遇，但信任成本极高"],
            "warning": ["过度依赖机巧，可能失去根基与真诚", "需防聪明反被聪明误，沦为孤家寡人", "真正的'奇'，需建立在'正'的深厚底蕴之上"]
        },
        "martial_art": {
            "name": "无常策",
            "essence": "兵者，诡道也。虚实相生，奇正相合。不追求固定招式，而以'击败对手'或'达成目标'为唯一要义。",
            "modern_reflection": "你在战略、投资、研发、危机处理等领域有惊人天赋。善于在红海中开辟蓝海。记住，最高明的'诡道'，是阳谋，是让人明知是计也不得不入彀的堂堂正正之谋。"
        },
        "destiny": {
            "partner": {"title": "洞幽伞主", "description": "TA的全局洞察与你的奇策妙计相结合，可布下天衣无缝的局。你们是顶尖的谋士组合。"},
            "rival": {"title": "青律剑君", "description": "你代表变化与混沌，TA代表秩序与光明。这是天性上的对抗，亦是江湖阴阳的两面。"}
        },
        "representatives": ["黄药师（离经叛道）", "贾诩（毒士奇谋）", "韦小宝（机变百出）"],
        "message": "千机变奇诡，破的是陈规，立的是新序。愿你这千机变，不为伤人，而为开道。你的江湖，当如一局珍珑，处处是生机，也处处是杀机。"
    },
    "洞幽": {
        "poem": "伞开如幕罗星象，世间纷扰掌中观。\n一步三算非疑重，全局在胸方坦然。\n情报即刃可御敌，人心似棋复盘难。\n冷眼静观风云起，帷幄深处定坤乾。",
        "personality": {
            "core": ["你拥有超越常人的洞察力与大局观，渴望掌控与预知", "信息是你的武器，耐心是你的铠甲", "你倾向于做幕后的执棋者，而非台上的棋子"],
            "behavior": ["谋定而后动，极少冒险", "善于利用资源与人性的规律达成目的", "是顶级的策略家、管理者，但可能因过于谨慎而显得神秘疏离"],
            "warning": ["过度的算计可能侵蚀真诚与激情，让人生沦为冰冷的棋局", "需防陷入信息过载的焦虑", "或因追求绝对控制而失去行动的勇气"]
        },
        "martial_art": {
            "name": "天罗心经",
            "essence": "天网恢恢，疏而不漏。布局如织网，需考虑每一根丝线的位置与受力。真正的胜利，在战斗开始前就已注定。",
            "modern_reflection": "你在咨询、分析、管理、风控等领域是天才。善于从庞杂信息中提炼关键，制定长远战略。记住，最高明的掌控，是让人自愿追随，而非被迫服从。"
        },
        "destiny": {
            "partner": {"title": "诡谲钺使", "description": "你能为TA的奇策提供最坚实的情报与局势支撑，你们的组合能让任何对手感到深不可测。"},
            "rival": {"title": "血怒尊主", "description": "TA的直来直往、以力破巧，是你精密计算中最难预测的'变数'，可能一力降十会，打乱你所有布局。"}
        },
        "representatives": ["诸葛亮（神机妙算）", "张良（运筹帷幄）", "范蠡（急流勇退）"],
        "message": "洞玄机张可御风雨，合起可做杖行。愿你这洞玄机，遮蔽的是风险，撑起的是未来。你的江湖，当如一张精密的星图，一切尽在掌握。"
    },
    "惊弦": {
        "poem": "弓如满月挂崖松，箭似流星破长空。\n十年磨锋无人问，一朝鸣弦天下惊。\n静如古潭深千尺，动则霹雳疾如风。\n世人都羡箭中鹊，谁见寒暑砥砺功？",
        "personality": {
            "core": ["你追求极致的精准与效率，信奉'十年磨一剑，一剑定乾坤'", "拥有惊人的专注力与耐心", "能在漫长蛰伏中保持冷静，只为等待那决定性的瞬间"],
            "behavior": ["不鸣则已，一鸣惊人", "厌恶无意义的纠缠，追求用最简洁、最直接的方式达成核心目标", "是顶尖的专家、狙击手，但可能在复杂人际中显得孤僻"],
            "warning": ["过度的专注可能让你视野变窄，忽视整体与环境", "需防因追求'唯一正确解'而变得偏执", "错失过程中的其他可能性与风景"]
        },
        "martial_art": {
            "name": "专注之道",
            "essence": "心、眼、手合一，万物皆虚，唯目标为实。将全部精神、技艺、时机凝聚于一点，其爆发之力可穿透一切。",
            "modern_reflection": "你在技术研发、外科手术、竞技体育、深度研究等领域能登峰造极。是解决关键难题的终极武器。记住，弓弦常张易断，人生也需要松弛与多元的滋养。"
        },
        "destiny": {
            "partner": {"title": "镇岳尊者", "description": "TA为你提供最稳定的发射平台与守护，让你能心无旁骛地瞄准目标。你们是'矛'与'盾'的完美结合。"},
            "rival": {"title": "流云仙客", "description": "TA的随性与多变，让你难以锁定。你追求'必中'，TA崇尚'无常'，彼此的节奏难以同步。"}
        },
        "representatives": ["小李飞刀（例无虚发）", "宫本武藏（剑禅合一）", "狙击手（一击必杀）"],
        "message": "惊弦魄出无悔，追求的是轨迹尽头那极致的绽放。愿你这惊弦魄，瞄准的是梦想，穿透的是迷茫。你的江湖，当如一道撕裂长空的箭光，纯粹而耀眼。"
    },
    "燎原": {
        "poem": "枪挑烈焰出云峰，一往无前势如虹。\n开拓每为天下先，守成非我辈之功。\n赤胆燃尽崎岖路，热血浇开荆棘丛。\n莫问前程几多远，但留足迹照征程。",
        "personality": {
            "core": ["你灵魂中燃烧着进取的火焰，充满开拓的激情与担当", "你是先驱，是破风者", "享受挑战未知、从零到一的创造过程，厌恶停滞与迂腐"],
            "behavior": ["行动迅捷，富有感染力与号召力", "善于在混沌中开辟道路，点燃希望", "是优秀的创业者、开拓者、领军者，但可能因冲得太快而忽略细节与后续巩固"],
            "warning": ["过度的锐进可能导致冒失、消耗过大，甚至孤独", "需防'先锋'沦为'孤军'", "要懂得建立后方，培养后继之力"]
        },
        "martial_art": {
            "name": "先锋诀",
            "essence": "其疾如风，侵掠如火。枪尖所指，便是方向。以无畏的冲锋撕开防线，为后来者踏平道路。",
            "modern_reflection": "你在创业、销售、新媒体、探险等需要锐气与行动力的领域光芒四射。是带动团队前进的引擎。记住，最锐利的枪尖也需要坚韧的枪杆，要注重自身的续航与团队的协同。"
        },
        "destiny": {
            "partner": {"title": "青律剑君", "description": "TA能为你热血澎湃的征程建立秩序与法度，将你的开拓成果巩固为基业，让你无后顾之忧。"},
            "rival": {"title": "洞幽伞主", "description": "TA的深谋远虑、谨慎布局，在你看来可能显得迟缓保守。你的迅猛突进，在TA眼中或为有勇无谋。"}
        },
        "representatives": ["霍去病（封狼居胥）", "孙悟空（打破天庭）", "成吉思汗（开疆拓土）"],
        "message": "燎原势出如龙，要的是那一往无前的胆魄。愿你这燎原势，开拓的是新天，点燃的是希望。你的江湖，当如野火燎原，充满生机与变革的力量。"
    }
}

# ==================== 计分函数 ====================
def calculate_weapon_scores(answers: Dict[int, int]) -> Dict[str, float]:
    """计算各武器得分"""
    scores = {weapon: 0.0 for weapon in WEAPON_TYPES.keys()}
    
    for question_id, option_index in answers.items():
        question = next((q for q in QUESTIONS if q["id"] == question_id), None)
        if question and 0 <= option_index < len(question["options"]):
            option = question["options"][option_index]
            for weapon, points in option["points"].items():
                scores[weapon] += points
    
    # 归一化处理，增加除零保护
    total = sum(scores.values())
    if total == 0:
        total = 1  # 【修复】避免除零错误
    scores = {k: v/total * 100 for k, v in scores.items()}
    
    return scores

def determine_primary_weapon(scores: Dict[str, float]) -> str:
    """确定主武器"""
    if not scores:
        return random.choice(list(WEAPON_TYPES.keys()))
    
    max_score = max(scores.values())
    candidates = [weapon for weapon, score in scores.items() if score == max_score]
    
    if len(candidates) > 1:
        priority_order = ["血怒", "青律", "镇岳", "流云", "洞幽", "诡谲", "惊弦", "燎原"]
        for weapon in priority_order:
            if weapon in candidates:
                return weapon
    
    return candidates[0]

# ==================== 测试页面组件 ====================
def render_question(question_index: int):
    """渲染题目"""
    question = QUESTIONS[question_index]
    
    st.markdown(f'<div class="question-card">', unsafe_allow_html=True)
    
    # 题目文本
    question_number = question_index + 1
    total_questions = len(QUESTIONS)
    st.markdown(f'### 第{question_number}/{total_questions}问')
    st.markdown(f'<p style="font-size: 1.2rem; color: #333333; line-height: 1.6;">{question["text"]}</p>', unsafe_allow_html=True)
    
    # 选项
    selected_option = st.session_state.answers.get(question["id"])
    
    cols = st.columns(2)
    for i, option in enumerate(question["options"]):
        with cols[i % 2]:
            option_text = option["text"]
            is_selected = (selected_option == i)
            
            button_type = "primary" if is_selected else "secondary"
            
            if st.button(
                option_text,
                key=f"q{question['id']}_opt{i}",
                type=button_type,
                use_container_width=True
            ):
                st.session_state.answers[question["id"]] = i
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_progress_bar():
    """渲染进度条"""
    total = len(QUESTIONS)
    current = st.session_state.current_question + 1
    progress = current / total * 100
    
    st.markdown(f"""
    <div class="progress-container">
        <div class="progress-bar" style="width: {progress}%"></div>
    </div>
    <div style="display: flex; justify-content: space-between; color: #666666; margin-top: 0.5rem; font-size: 0.9rem;">
        <span>已答 {current}/{total} 题</span>
        <span>{int(progress)}%</span>
    </div>
    """, unsafe_allow_html=True)

def render_navigation_buttons():
    """渲染导航按钮"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        if st.session_state.current_question > 0:
            if st.button("← 上一题", use_container_width=True, key="prev_btn"):
                st.session_state.current_question -= 1
                st.rerun()
    
    with col2:
        current_qid = QUESTIONS[st.session_state.current_question]["id"]
        is_answered = current_qid in st.session_state.answers
        
        if is_answered:
            if st.session_state.current_question < len(QUESTIONS) - 1:
                if st.button("下一题 →", use_container_width=True, key="next_btn"):
                    st.session_state.current_question += 1
                    st.rerun()
            else:
                if st.button("完成测试，查看结果", type="primary", use_container_width=True, key="finish_btn"):
                    calculate_and_show_result()
    
    with col3:
        if st.button("📋 答题进度", use_container_width=True, key="progress_btn"):
            st.session_state.show_jump_dialog = not st.session_state.show_jump_dialog
            st.rerun()
    
    # 答题进度对话框
    if st.session_state.show_jump_dialog:
        st.markdown("---")
        st.markdown("#### 答题进度")
        cols = st.columns(5)
        for i in range(len(QUESTIONS)):
            with cols[i % 5]:
                q_num = i + 1
                answered = QUESTIONS[i]["id"] in st.session_state.answers
                btn_color = "#222222" if answered else "#6c757d"
                btn_text = f"第{q_num}题"
                
                if st.button(
                    btn_text,
                    key=f"jump_{i}",
                    use_container_width=True,
                    type="primary" if answered else "secondary"
                ):
                    st.session_state.current_question = i
                    st.session_state.show_jump_dialog = False
                    st.rerun()

# ==================== 起始页 - 江湖名号与性别选择（修复后） ====================
def render_simple_start():
    """渲染起始页：名号 → 性别 → 武器预览 → 开始测试"""
    
    # 第一步：未输入名号
    if st.session_state.user_nickname is None:
        st.markdown("""
        <div style="text-align: center; padding: 3rem 1rem;">
            <h1 style="font-family: 'Noto Serif SC', serif; font-size: 3rem; font-weight: 700; color: #222222; margin-bottom: 1rem;">
                天命兵器谱
            </h1>
            <p style="font-size: 1.2rem; color: #666666; line-height: 1.6; max-width: 600px; margin: 0 auto 2rem;">
                五十道江湖之问，探寻你的本命武器。<br>
                从八大雅称神兵中，找到属于你的江湖路。
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        
        st.markdown("### ✍️ 请先留下你的江湖名号")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            nickname = st.text_input(
                "名号",
                placeholder="例如：踏雪无痕、江南烟雨客",
                key="nickname_input",
                label_visibility="collapsed"
            )
            
            if st.button("确认名号，继续前行", use_container_width=True, type="primary"):
                if nickname.strip():
                    st.session_state.user_nickname = nickname.strip()
                    st.rerun()
                else:
                    st.warning("请先留下你的江湖名号！")
        return

    # 第二步：已有名号，未选性别
    if st.session_state.user_gender is None:
        st.markdown(f"""
        <div style="text-align: center; padding: 2rem 1rem;">
            <h3 style="font-family: 'Noto Serif SC', serif; font-size: 1.8rem; color: #222222; margin-bottom: 0.5rem;">
                欢迎，{st.session_state.user_nickname} 少侠
            </h3>
            <p style="color: #666666;">
                请选择你的性别，这将决定你天命兵器的外观
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div style="text-align: center; padding: 2rem; border: 2px solid #4a86e8; border-radius: 12px; 
                        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%); margin-bottom: 1rem;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">⚔️</div>
                <h3 style="color: #1565c0;">男侠版</h3>
                <p style="color: #666666; font-size: 0.9rem;">霸烈刚猛，重器如山</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("选择男侠版", key="male_btn", use_container_width=True):
                st.session_state.user_gender = "男"
                st.rerun()
        
        with col2:
            st.markdown("""
            <div style="text-align: center; padding: 2rem; border: 2px solid #e91e63; border-radius: 12px; 
                        background: linear-gradient(135deg, #fce4ec 0%, #f8bbd9 100%); margin-bottom: 1rem;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">🌸</div>
                <h3 style="color: #c2185b;">女侠版</h3>
                <p style="color: #666666; font-size: 0.9rem;">柔中带刚，巧夺天工</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("选择女侠版", key="female_btn", use_container_width=True):
                st.session_state.user_gender = "女"
                st.rerun()
        
        # 【修复】移除重复的radio选择入口，仅保留两个大按钮
        return

    # 第三步：已有名号和性别，显示武器预览和开始测试按钮
    st.markdown(f"""
    <div style="text-align: center; padding: 3rem 1rem;">
        <h1 style="font-family: 'Noto Serif SC', serif; font-size: 3rem; font-weight: 700; color: #222222; margin-bottom: 1rem;">
            天命兵器谱
        </h1>
        <p style="font-size: 1.2rem; color: #666666; line-height: 1.6; max-width: 600px; margin: 0 auto 2rem;">
            {st.session_state.user_nickname} {st.session_state.user_gender}侠，<br>
            八大神兵已为你备好，静待天命之主。
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # 展示对应性别的武器预览
    st.markdown(f"### ⚔️ 八大天命神兵（{st.session_state.user_gender}侠版预览）")
    
    cols = st.columns(4)
    weapon_display = list(WEAPON_TYPES.items())
    
    for i, (weapon_key, weapon_info) in enumerate(weapon_display):
        with cols[i % 4]:
            try:
                image_path = get_weapon_image_path(weapon_key, st.session_state.user_gender)
                if os.path.exists(image_path):
                    st.image(image_path, use_container_width=True, caption=weapon_info['weapon'])
                else:
                    st.markdown(f"""
                    <div style="text-align: center; margin-bottom: 1.5rem; padding: 1rem; border-radius: 8px; background: #f8f9fa;">
                        <div style="font-size: 2rem; margin-bottom: 0.5rem;">{weapon_info['emoji']}</div>
                        <div style="font-family: 'Noto Serif SC', serif; font-size: 1.2rem; font-weight: 600; color: #8B4513;">
                            {weapon_info['weapon']}
                        </div>
                        <div style="font-size: 0.9rem; color: #666666;">{weapon_info['description']}</div>
                    </div>
                    """, unsafe_allow_html=True)
            except:
                st.markdown(f"""
                <div style="text-align: center; margin-bottom: 1.5rem; padding: 1rem; border-radius: 8px; background: #f8f9fa;">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">{weapon_info['emoji']}</div>
                    <div style="font-family: 'Noto Serif SC', serif; font-size: 1.2rem; font-weight: 600; color: #8B4513;">
                        {weapon_info['weapon']}
                    </div>
                    <div style="font-size: 0.9rem; color: #666666;">{weapon_info['description']}</div>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # 开始测试按钮（点击后才进入答题）
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("⚔️ 开始测试", type="primary", use_container_width=True, key="start_test_btn"):
            st.session_state.test_started = True
            st.rerun()
    
    if st.button("← 重新选择性别", use_container_width=False):
        st.session_state.user_gender = None
        st.rerun()

# ==================== 结果页面组件 ====================
def render_result_page(result_data: Dict):
    """渲染结果页面（分步揭示版）"""
    weapon_type = result_data["weapon_type"]
    weapon_info = WEAPON_TYPES[weapon_type]
    
    st.markdown('<div class="title">天命兵器谱</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="subtitle">
        {st.session_state.user_nickname} {st.session_state.user_gender}侠，你的江湖本命武器已揭晓
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # 【修复】仅当未揭示结果时才显示图片，避免重复
    if not st.session_state.result_revealed:
        st.markdown(f"### 🎭 看看你的天命之器（{st.session_state.user_gender}侠版）...")
        
        with st.container():
            st.markdown('<div class="weapon-image-container">', unsafe_allow_html=True)
            st.markdown('<div class="ink-mask"></div>', unsafe_allow_html=True)
            
            try:
                image_path = get_weapon_image_path(weapon_type, st.session_state.user_gender)
                if image_path and os.path.exists(image_path):
                    st.image(image_path, use_container_width=True, caption="", output_format="PNG")
                else:
                    st.markdown(f"""
                    <div style="text-align: center; padding: 3rem;">
                        <div style="font-size: 5rem; margin-bottom: 1rem;">{weapon_info['emoji']}</div>
                        <div style="color: #666666; font-size: 1.2rem;">此兵器正在等待天命之主...</div>
                    </div>
                    """, unsafe_allow_html=True)
            except:
                st.markdown(f"""
                <div style="text-align: center; padding: 3rem;">
                    <div style="font-size: 5rem;">{weapon_info['emoji']}</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("---")
    
    # 步骤2：揭示结果按钮
    if not st.session_state.result_revealed:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("⚡ 揭示天命结果", use_container_width=True, type="primary", key="reveal_result"):
                st.session_state.result_revealed = True
                st.rerun()
    else:
        # 已揭示，直接显示完整结果（不再显示图片）
        with st.spinner("正在解析天命之象..."):
            time.sleep(1.5)
        render_complete_result(result_data)

def render_complete_result(result_data: Dict):
    """渲染完整结果（个性化版本）"""
    weapon_type = result_data["weapon_type"]
    weapon_info = WEAPON_TYPES[weapon_type]
    weapon_detail = WEAPON_DETAILS[weapon_type]
    scores = result_data["scores"]
    
    # 【修复】删除冗余的 loading-dots 动画，仅保留上述 spinner
    # 结果揭示卡片 - 加入名号和性别
    st.markdown('<div class="result-reveal">', unsafe_allow_html=True)
    
    st.markdown(f"""
    <div style="margin-bottom: 1.5rem; color: #666666; font-size: 1.1rem;">
        江湖名号：<span style="color: #8B4513; font-weight: 600;">{st.session_state.user_nickname}</span>
        <span style="margin: 0 10px;">|</span>
        性别：<span style="color: #8B4513; font-weight: 600;">{st.session_state.user_gender}侠</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f'<div class="weapon-name">{weapon_info["weapon"]}</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="elegant-explanation">
        {weapon_info['elegant_explanation']}
    </div>
    """, unsafe_allow_html=True)
    st.markdown(f'<div class="title-name">{weapon_info["title"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="core-phrase">{weapon_info["core_phrase"]}</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div style="font-family: 'Noto Serif SC', serif; font-size: 1.1rem; color: #666666; 
                line-height: 1.8; margin: 1.5rem auto; max-width: 600px; font-style: italic; 
                text-align: center; padding: 1rem; background: linear-gradient(to right, #f8f9fa, #ffffff, #f8f9fa); 
                border-radius: 8px; border-left: 3px solid {weapon_info['color']};">
        {weapon_info['poem_line']}
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📊 武器契合度分析")
    render_radar_chart(scores)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📖 查看详细分析", use_container_width=True, key="detail_btn"):
            st.session_state.show_details = not st.session_state.show_details
            st.rerun()
    with col2:
        if st.button("🔄 重新测试", use_container_width=True, key="retest_btn"):
            reset_test()
    with col3:
        if st.button("📱 生成分享卡片", use_container_width=True, key="share_btn"):
            generate_share_card(result_data)
    
    if st.session_state.show_details:
        render_detailed_analysis(weapon_detail, weapon_type)
    
    st.markdown("---")
    st.markdown("#### 分享你的天命武器")
    st.markdown(f"""
    <div style="display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 1rem 0;">
        <span class="tag">#天命兵器谱</span>
        <span class="tag">#江湖人请选择你的武器</span>
        <span class="tag">#{weapon_info['weapon']}</span>
        <span class="tag">#{weapon_type}系传人</span>
    </div>
    """, unsafe_allow_html=True)

def render_radar_chart(scores: Dict[str, float]):
    """渲染雷达图"""
    weapons = [WEAPON_TYPES[w]["weapon"] for w in WEAPON_TYPES.keys()]
    values = [scores.get(w, 0) for w in WEAPON_TYPES.keys()]
    
    fig = go.Figure(data=go.Scatterpolar(
        r=values,
        theta=weapons,
        fill='toself',
        line=dict(color=WEAPON_TYPES[determine_primary_weapon(scores)]["color"], width=2),
        marker=dict(size=6, color=WEAPON_TYPES[determine_primary_weapon(scores)]["color"]),
        hovertemplate='%{theta}: %{r:.1f}%<extra></extra>'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                tickfont=dict(color='#666666'),
                gridcolor='rgba(0,0,0,0.1)',
                linecolor='rgba(0,0,0,0.1)'
            ),
            angularaxis=dict(
                tickfont=dict(color='#666666'),
                gridcolor='rgba(0,0,0,0.1)'
            ),
            bgcolor='rgba(255,255,255,0.5)'
        ),
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=350,
        margin=dict(l=50, r=50, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_detailed_analysis(weapon_detail: Dict, weapon_type: str):
    """渲染详细分析"""
    st.markdown("---")
    st.markdown("## 📖 详细分析")
    
    with st.expander("🎭 人格特质", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("##### 核心特质")
            for trait in weapon_detail["personality"]["core"]:
                st.markdown(f"• {trait}")
            st.markdown("##### 行事风格")
            for behavior in weapon_detail["personality"]["behavior"]:
                st.markdown(f"• {behavior}")
        with col2:
            st.markdown("##### 潜在之缺")
            for warning in weapon_detail["personality"]["warning"]:
                st.markdown(f"• {warning}")
            st.markdown("##### 命格判词")
            st.markdown(f'<div style="font-family: \'Noto Serif SC\', serif; font-size: 1rem; line-height: 1.8; color: #666666; padding: 1rem; background: #f8f9fa; border-radius: 8px;">{weapon_detail["poem"]}</div>', unsafe_allow_html=True)
    
    with st.expander("🗡️ 武学心法", expanded=False):
        st.markdown(f"**{weapon_detail['martial_art']['name']}**")
        st.info(weapon_detail['martial_art']['essence'])
        st.markdown("**现代映照**")
        st.success(weapon_detail['martial_art']['modern_reflection'])
    
    with st.expander("💞 宿命之缘", expanded=False):
        partner = weapon_detail["destiny"]["partner"]
        rival = weapon_detail["destiny"]["rival"]
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("##### 天命搭档")
            st.markdown(f"**{partner['title']}**")
            st.markdown(partner["description"])
        with col2:
            st.markdown("##### 毕生之敌")
            st.markdown(f"**{rival['title']}**")
            st.markdown(rival["description"])
    
    with st.expander("🌟 代表人物", expanded=False):
        for rep in weapon_detail["representatives"]:
            st.markdown(f"• {rep}")
        st.markdown("---")
        st.markdown("**专属寄语**")
        st.markdown(f'<div style="font-size: 1.1rem; color: #333333; font-style: italic; padding: 1rem; background: #f8f9fa; border-radius: 8px;">{weapon_detail["message"]}</div>', unsafe_allow_html=True)

def generate_share_card(result_data: Dict):
    """生成个性化分享卡片"""
    weapon_type = result_data["weapon_type"]
    weapon_info = WEAPON_TYPES[weapon_type]
    nickname = st.session_state.get('user_nickname', '江湖无名客')
    gender = st.session_state.get('user_gender', '侠')
    
    share_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;700&display=swap');
            body {{
                margin: 0;
                padding: 2rem;
                background: white;
                font-family: 'Noto Serif SC', serif;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }}
            .share-card {{
                width: 400px;
                background: white;
                border: 2px solid #8B4513;
                border-radius: 16px;
                padding: 2rem;
                text-align: center;
                box-shadow: 0 10px 30px rgba(139, 69, 19, 0.1);
            }}
            .user-info {{
                color: #666666;
                margin-bottom: 1rem;
                font-size: 0.9rem;
            }}
            .user-name {{
                color: #8B4513;
                font-weight: 600;
            }}
            .weapon-emoji {{
                font-size: 4rem;
                margin-bottom: 1rem;
            }}
            .weapon-name {{
                font-size: 2.2rem;
                font-weight: 700;
                color: #8B4513;
                margin: 0.5rem 0;
                letter-spacing: 2px;
            }}
            .title-name {{
                font-size: 1.2rem;
                color: #996633;
                margin: 0.5rem 0;
                font-style: italic;
            }}
            .core-phrase {{
                font-size: 1.4rem;
                color: #222222;
                margin: 1.5rem 0;
                padding: 1rem;
                background: #f8f9fa;
                border-radius: 8px;
                border-left: 4px solid #8B4513;
            }}
            .description {{
                color: #666666;
                line-height: 1.6;
                margin: 1rem 0;
            }}
            .hashtag {{
                color: #999999;
                font-size: 0.9rem;
                margin-top: 2rem;
            }}
        </style>
    </head>
    <body>
        <div class="share-card">
            <div class="user-info">
                <span class="user-name">{nickname}</span> · {gender}侠
            </div>
            <div class="weapon-emoji">{weapon_info['emoji']}</div>
            <div class="weapon-name">{weapon_info['weapon']}</div>
            <div class="title-name">{weapon_info['title']}</div>
            <div class="core-phrase">{weapon_info['core_phrase']}</div>
            <div class="description">{weapon_info['description']}</div>
            <div class="hashtag">#天命兵器谱 #江湖人请选择你的武器</div>
        </div>
    </body>
    </html>
    """
    
    st.markdown("---")
    st.markdown("#### 分享卡片预览")
    st.components.v1.html(share_html, height=500)
    
    b64_html = base64.b64encode(share_html.encode()).decode()
    href = f'<a href="data:text/html;base64,{b64_html}" download="天命兵器谱_{weapon_info["weapon"]}.html" style="display: inline-block; padding: 12px 24px; background: #8B4513; color: white; text-decoration: none; border-radius: 8px; font-weight: 500; margin: 1rem 0;">📥 下载分享卡片</a>'
    st.markdown(href, unsafe_allow_html=True)
    st.info("下载后在浏览器中打开，然后截图分享")

# ==================== 辅助函数 ====================
def calculate_and_show_result():
    """计算并显示结果"""
    scores = calculate_weapon_scores(st.session_state.answers)
    primary_weapon = determine_primary_weapon(scores)
    
    result_data = {
        "user_id": st.session_state.user_id,
        "test_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "duration": (datetime.now() - st.session_state.start_time).total_seconds(),
        "weapon_type": primary_weapon,
        "scores": scores,
        "answers": st.session_state.answers.copy()
    }
    
    st.session_state.result_data = result_data
    st.session_state.test_completed = True

def reset_test():
    """重置测试（保留名号和性别）"""
    test_keys = ['current_question', 'answers', 'test_completed', 'result_data',
                 'show_details', 'result_revealed', 'test_started']
    for key in test_keys:
        if key in st.session_state:  # 【修复】检查键是否存在
            del st.session_state[key]
    # 【修复】重置开始时间
    st.session_state.start_time = datetime.now()
    st.rerun()

# ==================== 主应用逻辑 ====================
def main():
    inject_custom_css()
    init_session_state()
    
    # 未开始测试 → 显示起始页（名号/性别/预览）
    if not st.session_state.get('test_started', False):
        render_simple_start()
        return
    
    # 已开始测试，未完成 → 答题页
    if not st.session_state.test_completed:
        st.markdown('<div class="title">天命兵器谱</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="subtitle">
            {st.session_state.user_nickname} {st.session_state.user_gender}侠，请凭本心选择
        </div>
        """, unsafe_allow_html=True)
        
        render_progress_bar()
        render_question(st.session_state.current_question)
        render_navigation_buttons()
    else:
        # 已完成测试 → 结果页
        if st.session_state.result_data:
            render_result_page(st.session_state.result_data)
        else:
            calculate_and_show_result()
    
    # 侧边栏
    with st.sidebar:
        if st.session_state.user_nickname:
            st.markdown(f"### 👤 江湖名号")
            st.markdown(f"**{st.session_state.user_nickname}**")
            st.markdown(f"**性别：** {st.session_state.user_gender}侠")
            st.markdown("---")
        
        st.markdown("### 📊 测试信息")
        st.markdown(f"**用户ID:** `{st.session_state.user_id}`")
        st.markdown(f"**已答题:** {len(st.session_state.answers)}/{len(QUESTIONS)}")
        
        if st.session_state.start_time:
            duration = datetime.now() - st.session_state.start_time
            minutes = int(duration.total_seconds() // 60)
            seconds = int(duration.total_seconds() % 60)
            st.markdown(f"**用时:** {minutes}分{seconds}秒")
        
        st.markdown("---")
        if st.button("🔄 重新测试", use_container_width=True, key="sidebar_reset"):
            reset_test()
        if st.button("🏠 返回首页", use_container_width=True, key="sidebar_home"):
            # 保留用户信息，只重置测试状态
            test_keys = ['current_question', 'answers', 'test_completed', 'result_data',
                         'show_details', 'result_revealed', 'test_started']
            for key in test_keys:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()
        
        st.markdown("---")
        st.markdown(f"### ⚔️ 八大雅称神兵（{st.session_state.user_gender if st.session_state.user_gender else ''}侠版）")
        for weapon_key, weapon_info in WEAPON_TYPES.items():
            st.markdown(f"{weapon_info['emoji']} **{weapon_info['weapon']}**")
            st.caption(f"{weapon_info['description']}")

# ==================== 运行应用 ====================
if __name__ == "__main__":
    main()