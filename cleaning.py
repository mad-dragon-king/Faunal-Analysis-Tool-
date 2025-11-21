import pandas as pd
import numpy as np
import re
from config import BONE_NAME_MAP
def clean_faunal_data(df):
    # # 1. 读取数据
    # df = pd.read_excel(input_file)
    df.columns = df.columns.str.strip()

    # 2. 重命名字段（只保留分析所需）
    rename_dict = {
        '骨骼编号': "bonenumber",
        # "遗址名": "site",
        "探方": "trench",
        '单位': "feature",
        "层位": "layer",
        "分期": "phase",
        "动物种属": "taxon",
        "左/右": "side",
        "骨骼名称": "skeletal_element",
        "骨骼完整程度": "bone_completeness",
        # "数量": "count",
        # "性别": "sex",
        # "年龄": "age",
    }

    missing_cols = [col for col in rename_dict if col not in df.columns]
    if missing_cols:
        print("⚠️ 以下列在数据中不存在，请检查表头或列名是否正确：", missing_cols)

    df = df.rename(columns=rename_dict)

    # 3. 仅保留有用列
    df = df[list(rename_dict.values())]

    # 4. 去掉缺少物种或骨骼名的行
    df = df.dropna(subset=["taxon", "skeletal_element"])

        # === 添加清洗追踪 ===
    df, trace_taxon = apply_with_trace(df, "taxon", "taxon_clean", clean_taxon_data)
    df, trace_side = apply_with_trace(df, "side", "side_clean", clean_side_data)
    df, trace_bone = apply_with_trace(df, "skeletal_element", "element_clean", normalize_bone_name)
    df, trace_integrity = apply_with_trace(df, "bone_completeness", "integrity_clean", clean_integrity)

    trace_all = pd.concat([
        trace_taxon.assign(field="taxon"),
        trace_side.assign(field="side"),
        trace_bone.assign(field="element"),
        trace_integrity.assign(field="integrity")
    ], ignore_index=True)

    trace_all.to_excel("cleaning_trace.xlsx", index=False)

    return df


def clean_taxon_data(taxon):
    if pd.isna(taxon):
        return None
    
    s = str(taxon)
    s = s.strip()
    
    # 全角转半角函数保持不变
    def full2half(text):
        res = ""
        for char in text:
            code = ord(char)
            if 0xFF01 <= code <= 0xFF5E:
                char = chr(code - 0xFEE0)
            elif code == 0x3000:
                char = " "
            res += char
        return res
    s = full2half(s)

    # 检查是否需要留空
    if "?" in s or "？" in s or '/' in s or s=='-' or s=='待查动物' or s =='不明动物':
        return None 


    s = re.sub(r"\s+", "", s)
    return s


user_keep_uncertain = True  # 保留但去掉问号
def normalize_bone_name(name, normalization_dict = BONE_NAME_MAP):
    if pd.isna(name):#检测缺失值
        return "unidentified"

    n = str(name).strip()
    n = n.replace("\u3000", "")

    def clean_question_marks(text, keep_uncertain=True):

        if keep_uncertain:
            # 保留条目，但删除问号
            return text.replace("?", "").replace("？", "").strip()
        else:
            # 若含问号直接拒绝
            return None if ("?" in text or "？" in text) else text.strip()
        
    n = clean_question_marks(n)
    # 直接映射
    if n in normalization_dict:
        return normalization_dict[n]

    # 兜底
    return "unidentified"

def clean_side_data(side):
    if pd.isna(side):
        return None
    
    s = str(side)
    s = s.strip()
    
    # 全角转半角函数保持不变
    def full2half(text):
        res = ""
        for char in text:
            code = ord(char)
            if 0xFF01 <= code <= 0xFF5E:
                char = chr(code - 0xFEE0)
            elif code == 0x3000:
                char = " "
            res += char
        return res
    s = full2half(s)

    # 检查是否需要留空
    if "?" in s or "？" in s or '/' in s or '-' in s:
        return None 

    s = re.sub(r"\s+", "", s)
    return s


def clean_integrity(x):

    # nan → 未知
    if pd.isna(x):
        return '未知'

    # 统一格式
    x = str(x).strip()

    # --- 第一层：标准三类直接返回 ---
    if x in ['>3/4', '>1/2', '<1/2']:
        return x

    # --- 第二层：去除问号并重试 ---
    if '？' in x or '?' in x:
        x = x.replace('？', '').replace('?', '').strip()
        if x in ['>3/4', '>1/2', '<1/2']:
            return x

    # --- 第三层：处理明确属于“小于 1/2”的情况 ---
    if x in ['<1/4', '>1/4']:
        return '<1/2'

    # --- 第四层：<3/4 按你新要求归为 >1/2（宽松处理） ---
    if x == '<3/4':
        return '>1/2'

    # --- 其余所有情况（任何文字、符号、小数、异常内容） → 未知 ---
    return '未知'


def apply_with_trace(df, col_raw, col_clean, func):
    """
    对 df[col_raw] 应用 func，结果写入 col_clean，
    并生成一个追踪表（记录原始值 ≠ 清洗结果的行）。
    """
    # 1. 生成清洗列
    df[col_clean] = df[col_raw].apply(func)

    # 2. 追踪表：只记录被改动的行
    trace_df = df[df[col_raw] != df[col_clean]][["bonenumber", col_raw, col_clean]]

    return df, trace_df
