def create_problem_template(grade, title):
    """
    生成题目模板
    """
    import os
    from datetime import datetime
    
    date_str = datetime.now().strftime('%Y-%m-%d')
    filename = f"{date_str}-{title}.md"
    path = os.path.join(f"grade{grade}", filename)
    
    template = f"""# {title}

- **日期**: {date_str}
- **年级**: {grade}年级
- **知识点**: [待补充]
- **难度**: ⭐⭐⭐

## 题目描述

[在此处输入题目]

---

## 答案与解析

<details>
<summary>点击查看答案</summary>

**答案**: 

**解析**:

</details>
"""
    
    with open(path, 'w') as f:
        f.write(template)
    print(f"已创建模板: {path}")

if __name__ == "__main__":
    print("运行示例: create_problem_template(2, '找规律填数')")
