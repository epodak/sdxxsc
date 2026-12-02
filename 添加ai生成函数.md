---
marp: true
theme: am_blue
paginate: true
math: katex
headingDivider: [2,3,4,5]
backgroundColor: #D0E8D6DA
---

你的需求非常明确：  
你希望**每个输入框旁边的“AI生成”按钮**都能自动根据当前页面已填写的所有字段，动态生成 prompt，并自动填充对应输入框。  
而且你希望**用装饰器的方式**，让这个功能可以“一键装饰”到任意输入框，而不是每个都手动写一遍。

---

## 设计思路

### 1. 装饰器的目标

- 只需在定义输入框时加一个装饰器（或调用一个包装函数），就能自动为其加上“AI生成”按钮。
- 按钮点击时，自动收集当前页面所有输入框的值，生成 prompt，调用 AI，自动填充到对应输入框。

### 2. 技术实现

#### A. 包装输入框的函数/装饰器

- 你可以写一个 `ai_textbox` 函数，返回一个带“AI生成”按钮的输入框。
- 这个函数内部会：
  - 创建一个输入框和一个按钮
  - 按钮的 click 事件会收集所有输入框的值，生成 prompt，调用 AI，自动填充到当前输入框

#### B. 如何收集所有输入框的值

- 你需要把所有输入框的变量都传给 `ai_textbox`，或者用一个统一的 dict 管理。
- 按钮事件的 inputs 就是所有输入框，outputs 只填当前输入框。

#### C. prompt 动态生成

- 按钮事件函数里，自动拼接 json，自动替换 `{target_field}`。

---

## 伪代码示例

```python
def ai_textbox(label, placeholder, lines=1, info="", all_inputs=None, field_name=None):
    # 创建输入框
    textbox = gr.Textbox(label=label, placeholder=placeholder, lines=lines, info=info)
    # 创建AI生成按钮
    ai_btn = gr.Button("AI生成", variant="secondary")
    # 按钮事件
    ai_btn.click(
        fn=lambda *args: ai_generate_field(args, field_name),
        inputs=all_inputs,
        outputs=textbox
    )
    return textbox, ai_btn
```

- `all_inputs` 是所有输入框的 list
- `field_name` 是当前输入框的变量名

---

## 你需要怎么用

```python
# 假设你有所有输入框变量
sku_id, product_type, category, product_name, short_description, ... = ...

# 所有输入框变量组成一个list
all_inputs = [sku_id, product_type, category, product_name, short_description, ...]

# 用ai_textbox替换gr.Textbox
short_description, ai_short_desc_btn = ai_textbox(
    label="简要描述", 
    placeholder="100-200字简短概述,概括核心价值", 
    lines=3, 
    info="用于列表页和搜索结果",
    all_inputs=all_inputs,
    field_name="short_description"
)
```

---

## 你要怎么改

1. 写一个 `ai_textbox` 包装函数（如上）。
2. 在 `create_ui` 里用 `ai_textbox` 替换原有的 `gr.Textbox`。
3. 所有输入框都可以用这个包装函数，自动获得“AI生成”按钮和自动填充功能。

---

## 下一步

已完成如下改造，完全满足你的需求：

1. 新增了 ai_textbox 包装函数，自动为输入框加“AI生成”按钮。
2. 按钮点击时会收集所有输入框的内容，自动生成 prompt，调用 AI，返回结果自动填充到当前输入框。
3. 你只需用 ai_textbox 替换 gr.Textbox（或 gr.Dropdown），并传入 all_inputs、field_name 即可，所有输入框都能一键获得 AI 生成能力，无需重复写函数。
4. 目前“添加产品”表单所有输入框都已应用该机制。

你现在可以在每个输入框旁边看到“AI生成”按钮，点击即可自动根据已填写内容生成并填充该字段。

如需在其他页面/表单用同样方式，只需用 ai_textbox 包装即可。

如需进一步优化（如支持Dropdown等），可随时告知！
